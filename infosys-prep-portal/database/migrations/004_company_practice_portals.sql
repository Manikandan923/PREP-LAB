USE infosys_prep;

CREATE TABLE companies (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  slug VARCHAR(80) NOT NULL UNIQUE,
  name VARCHAR(120) NOT NULL,
  description TEXT NOT NULL,
  icon VARCHAR(40) NOT NULL,
  color VARCHAR(20) NOT NULL,
  disclaimer TEXT NOT NULL,
  categories JSON NOT NULL,
  tracks JSON NOT NULL,
  is_active BOOLEAN NOT NULL DEFAULT TRUE,
  INDEX idx_companies_active_name (is_active, name)
);

CREATE TABLE company_problems (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  company_id BIGINT NOT NULL,
  problem_id BIGINT NOT NULL,
  category_slug VARCHAR(80) NOT NULL,
  track_slug VARCHAR(40) NOT NULL,
  UNIQUE KEY uq_company_problem (company_id, problem_id),
  INDEX idx_company_problem_category (company_id, category_slug, track_slug),
  INDEX idx_company_problem_problem (problem_id),
  CONSTRAINT fk_company_problems_company
    FOREIGN KEY (company_id) REFERENCES companies(id) ON DELETE CASCADE,
  CONSTRAINT fk_company_problems_problem
    FOREIGN KEY (problem_id) REFERENCES problems(id) ON DELETE CASCADE
);
