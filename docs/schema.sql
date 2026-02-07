-- SQL Schema Design for SPQES

-- Table to store service provider details (optional, if we track providers separately)
CREATE TABLE service_providers (
    provider_id VARCHAR(50) PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Table to store evaluation results
CREATE TABLE evaluations (
    evaluation_id SERIAL PRIMARY KEY,
    provider_id VARCHAR(50) NOT NULL REFERENCES service_providers(provider_id),
    
    -- Input Parameters
    years_of_experience NUMERIC(5, 2) NOT NULL,
    completed_projects INTEGER NOT NULL,
    primary_skill_level VARCHAR(20) NOT NULL, -- 'Junior', 'Intermediate', 'Advanced', 'Expert'
    client_rating NUMERIC(3, 2) NOT NULL CHECK (client_rating >= 0 AND client_rating <= 5.0),
    profile_completeness NUMERIC(5, 2) NOT NULL CHECK (profile_completeness >= 0 AND profile_completeness <= 100.0),
    
    -- Calculated Outputs
    quality_score NUMERIC(5, 2) NOT NULL CHECK (quality_score >= 0 AND quality_score <= 100.0),
    quality_category VARCHAR(10) NOT NULL, -- 'Low', 'Medium', 'High'
    
    -- Score Breakdown (Storing these helps in analytics/debugging)
    score_experience NUMERIC(5, 2) NOT NULL,
    score_projects NUMERIC(5, 2) NOT NULL,
    score_skill NUMERIC(5, 2) NOT NULL,
    score_rating NUMERIC(5, 2) NOT NULL,
    score_profile NUMERIC(5, 2) NOT NULL,
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Index for faster retrieval by provider
CREATE INDEX idx_evaluations_provider_id ON evaluations(provider_id);
