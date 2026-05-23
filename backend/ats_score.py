import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import re
from typing import List, Tuple
import logging

logger = logging.getLogger(__name__)

_model = None

def get_model():
    global _model
    if _model is None:
        logger.info("Loading SentenceTransformer model...")
        _model = SentenceTransformer("all-MiniLM-L6-v2")
        logger.info("Model loaded successfully")
    return _model

def extract_keywords(text: str) -> List[str]:
    """Extract technical keywords and short phrases"""
    keywords = []
    parts = re.split(r'[,\n·•-]', text)
    
    stopwords = {
        'and', 'with', 'in', 'the', 'a', 'an', 'of', 'for', 'to', 'from', 'is', 'are', 'be', 
        'have', 'has', 'or', 'that', 'this', 'as', 'on', 'at', 'by', 'up', 'about', 'into'
    }
    
    tech_indicators = ['api', 'ssl', 'seo', 'ui', 'ux', 'qa', 'rest', 'json', 'xml', 'sql', 
                      'nosql', 'docker', 'aws', 'azure', 'gcp', 'react', 'node', 'python']
    
    for part in parts:
        part = part.strip()
        if len(part) < 2:
            continue
        
        if len(part) > 50:
            words = re.findall(r'\b[a-zA-Z0-9]{3,}\b', part)
            for word in words:
                word_lower = word.lower()
                if (word_lower not in stopwords and 
                    (any(ind in word_lower for ind in tech_indicators) or 
                     len(word) > 3 and re.match(r'^[A-Z][a-z]+', word))):
                    keywords.append(word)
        else:
            # Prefer exact phrases with capitals or tech terms
            if any(ind in part.lower() for ind in tech_indicators) or re.search(r'[A-Z]{2,}', part):
                keywords.append(part)
    
    # Deduplicate preserving order
    seen = set()
    unique = []
    for kw in keywords:
        lower = kw.lower()
        if lower not in seen:
            seen.add(lower)
            unique.append(kw)
    return unique

def calculate_ats_score(resume_skills: str, job_description: str) -> Tuple[float, List[str], List[str]]:
    """
    Calculate ATS score using keyword + semantic matching.
    Returns (score, matched_skills, missing_skills)
    """
    # Parse resume skills
    resume_list = [s.strip() for s in resume_skills.split(",") if s.strip()]
    resume_list = list(set(resume_list))  # dedupe
    
    if not resume_list:
        return 0.0, [], ["No skills extracted from resume"]
    
    # Parse job description lines
    job_lines = []
    for line in job_description.split("\n"):
        line = line.strip()
        if line:
            if "·" in line or "•" in line:
                parts = re.split(r'[·•-]', line)
                job_lines.extend([p.strip() for p in parts if p.strip()])
            else:
                job_lines.append(line)
    
    job_lines = [line for line in job_lines if len(line) > 5]
    
    if not job_lines:
        return 0.0, [], job_lines
    
    # Extract job keywords
    all_job_keywords = []
    for line in job_lines:
        keywords = extract_keywords(line)
        all_job_keywords.extend(keywords)
    all_job_keywords = list(set(all_job_keywords))
    
    # 1. Keyword matching (original logic ~70%)
    keyword_matches = []
    keyword_score = 0.0
    
    for job_item in job_lines:
        job_item_lower = job_item.lower()
        matched = False
        
        for resume_skill in resume_list:
            skill_lower = resume_skill.lower()
            job_keywords = extract_keywords(job_item)
            
            # Substring or exact keyword match
            if skill_lower in job_item_lower or any(skill_lower == kw.lower() or skill_lower in kw.lower() for kw in job_keywords):
                matched = True
                break
        
        if matched:
            keyword_matches.append(job_item)
    
    keyword_score = len(keyword_matches) / len(job_lines)
    
    # 2. Semantic matching (~30%)
    try:
        model = get_model()
        
        # Embed resume skills
        resume_embeddings = model.encode(resume_list)
        
        # Embed job items
        job_embeddings = model.encode(job_lines)
        
        # Cosine similarities
        similarities = cosine_similarity(resume_embeddings, job_embeddings)
        
        semantic_matches = []
        semantic_scores = []
        
        for i, job_item in enumerate(job_lines):
            max_sim = np.max(similarities[:, i]) if similarities.shape[1] > i else 0
            if max_sim > 0.6:  # threshold
                semantic_matches.append(job_item)
                semantic_scores.append(max_sim)
        
        semantic_score = np.mean(semantic_scores) if semantic_scores else 0.0
        
    except Exception as e:
        logger.warning(f"Semantic matching failed: {e}")
        semantic_score = 0.0
        semantic_matches = []
    
    # Combined score
    final_score = 0.7 * keyword_score + 0.3 * semantic_score
    final_score = round(final_score * 100, 2)
    
    # Final matched = union of keyword + semantic
    all_matched = list(set(keyword_matches + semantic_matches))
    missing_skills = [item for item in job_lines if item not in all_matched]
    
    logger.info(f"Keyword score: {keyword_score:.2f}, Semantic: {semantic_score:.2f}, Final: {final_score}")
    
    return final_score, all_matched, missing_skills

