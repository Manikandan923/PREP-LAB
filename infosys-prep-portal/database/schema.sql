CREATE DATABASE IF NOT EXISTS infosys_prep CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE infosys_prep;

CREATE TABLE users (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(120) NOT NULL,
  email VARCHAR(255) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  role ENUM('student','admin') NOT NULL DEFAULT 'student',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE rounds (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  slug VARCHAR(40) NOT NULL UNIQUE,
  name VARCHAR(120) NOT NULL,
  sequence INT NOT NULL UNIQUE
);

CREATE TABLE levels (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  round_id BIGINT NOT NULL,
  slug VARCHAR(40) NOT NULL,
  name VARCHAR(100) NOT NULL,
  sequence INT NOT NULL,
  UNIQUE KEY uq_levels_round_slug (round_id, slug),
  UNIQUE KEY uq_levels_round_sequence (round_id, sequence),
  FOREIGN KEY (round_id) REFERENCES rounds(id) ON DELETE CASCADE
);

CREATE TABLE topics (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100) NOT NULL UNIQUE,
  category VARCHAR(50) NOT NULL,
  round_id BIGINT NULL,
  level_id BIGINT NULL,
  FOREIGN KEY (round_id) REFERENCES rounds(id),
  FOREIGN KEY (level_id) REFERENCES levels(id)
);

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

CREATE TABLE problems (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  title VARCHAR(200) NOT NULL,
  slug VARCHAR(220) NOT NULL UNIQUE,
  statement TEXT NOT NULL,
  input_format TEXT,
  output_format TEXT,
  constraints_text TEXT,
  difficulty ENUM('easy','medium','hard','advanced') NOT NULL,
  topic_id BIGINT NOT NULL,
  round_id BIGINT NULL,
  level_id BIGINT NULL,
  explanation TEXT,
  core_concept TEXT,
  pattern VARCHAR(120),
  common_mistake TEXT,
  edge_cases TEXT,
  expected_approach TEXT,
  brute_force_approach TEXT,
  optimized_approach TEXT,
  constraints_rationale TEXT,
  time_complexity VARCHAR(80),
  space_complexity VARCHAR(80),
  time_limit_ms INT NOT NULL DEFAULT 1000,
  memory_limit_mb INT NOT NULL DEFAULT 256,
  sample_input TEXT,
  sample_output TEXT,
  starter_python TEXT,
  starter_java TEXT,
  starter_cpp TEXT,
  starter_c TEXT,
  starter_javascript TEXT,
  solution_python LONGTEXT,
  solution_java LONGTEXT,
  solution_cpp LONGTEXT,
  solution_javascript LONGTEXT,
  is_published BOOLEAN DEFAULT TRUE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (topic_id) REFERENCES topics(id),
  FOREIGN KEY (round_id) REFERENCES rounds(id),
  FOREIGN KEY (level_id) REFERENCES levels(id),
  INDEX idx_problems_round_level (round_id, level_id, is_published),
  INDEX idx_problems_topic_difficulty (topic_id, difficulty, is_published)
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
  FOREIGN KEY (company_id) REFERENCES companies(id) ON DELETE CASCADE,
  FOREIGN KEY (problem_id) REFERENCES problems(id) ON DELETE CASCADE
);

CREATE TABLE hints (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  problem_id BIGINT NOT NULL,
  level INT NOT NULL,
  hint_text TEXT NOT NULL,
  UNIQUE(problem_id, level),
  FOREIGN KEY (problem_id) REFERENCES problems(id) ON DELETE CASCADE
);

CREATE TABLE test_cases (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  problem_id BIGINT NOT NULL,
  input_data LONGTEXT NOT NULL,
  expected_output LONGTEXT NOT NULL,
  is_hidden BOOLEAN DEFAULT TRUE,
  case_type ENUM('sample','visible','hidden','edge') NOT NULL DEFAULT 'hidden',
  weight INT DEFAULT 1,
  FOREIGN KEY (problem_id) REFERENCES problems(id) ON DELETE CASCADE,
  INDEX idx_test_cases_problem_visibility (problem_id, is_hidden, case_type)
);

CREATE TABLE languages (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  slug VARCHAR(30) NOT NULL UNIQUE,
  display_name VARCHAR(60) NOT NULL,
  enabled BOOLEAN NOT NULL DEFAULT TRUE,
  executor_key VARCHAR(60) NOT NULL
);

CREATE TABLE submissions (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  user_id BIGINT NOT NULL,
  problem_id BIGINT NOT NULL,
  language VARCHAR(30) NOT NULL,
  source_code LONGTEXT NOT NULL,
  status ENUM('queued','running','accepted','wrong_answer','compile_error','runtime_error','timeout','system_error') NOT NULL DEFAULT 'queued',
  passed_count INT DEFAULT 0,
  total_count INT DEFAULT 0,
  hidden_total INT NOT NULL DEFAULT 0,
  hidden_passed INT NOT NULL DEFAULT 0,
  failure_category VARCHAR(40) NULL,
  hints_used INT NOT NULL DEFAULT 0,
  time_taken_seconds INT NOT NULL DEFAULT 0,
  execution_ms INT NULL,
  memory_kb INT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(id),
  FOREIGN KEY (problem_id) REFERENCES problems(id)
);

CREATE TABLE submission_results (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  submission_id BIGINT NOT NULL,
  test_case_id BIGINT NOT NULL,
  passed BOOLEAN NOT NULL,
  actual_output LONGTEXT,
  error_message TEXT,
  execution_ms INT NULL,
  FOREIGN KEY (submission_id) REFERENCES submissions(id) ON DELETE CASCADE,
  FOREIGN KEY (test_case_id) REFERENCES test_cases(id) ON DELETE CASCADE
);

CREATE TABLE interview_questions (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  round ENUM('technical','project','hr','managerial') NOT NULL,
  category VARCHAR(80) NULL,
  question TEXT NOT NULL,
  ideal_answer TEXT,
  difficulty ENUM('easy','medium','hard') DEFAULT 'medium'
);

CREATE TABLE mock_tests (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  title VARCHAR(200) NOT NULL,
  round VARCHAR(50) NOT NULL,
  duration_minutes INT NOT NULL,
  published BOOLEAN DEFAULT TRUE
);

CREATE TABLE mock_test_questions (
  mock_test_id BIGINT NOT NULL,
  problem_id BIGINT NOT NULL,
  question_order INT NOT NULL,
  PRIMARY KEY(mock_test_id, problem_id),
  FOREIGN KEY(mock_test_id) REFERENCES mock_tests(id) ON DELETE CASCADE,
  FOREIGN KEY(problem_id) REFERENCES problems(id) ON DELETE CASCADE
);

CREATE TABLE user_progress (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  user_id BIGINT NOT NULL,
  topic_id BIGINT NOT NULL,
  attempted INT DEFAULT 0,
  solved INT DEFAULT 0,
  accuracy DECIMAL(5,2) DEFAULT 0,
  hints_used INT NOT NULL DEFAULT 0,
  time_spent_seconds INT NOT NULL DEFAULT 0,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  UNIQUE(user_id, topic_id),
  FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE,
  FOREIGN KEY(topic_id) REFERENCES topics(id) ON DELETE CASCADE
);

CREATE TABLE user_problem_progress (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  user_id BIGINT NOT NULL,
  problem_id BIGINT NOT NULL,
  attempts INT NOT NULL DEFAULT 0,
  solved BOOLEAN NOT NULL DEFAULT FALSE,
  hints_used INT NOT NULL DEFAULT 0,
  time_spent_seconds INT NOT NULL DEFAULT 0,
  UNIQUE KEY uq_user_problem_progress (user_id, problem_id),
  FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
  FOREIGN KEY (problem_id) REFERENCES problems(id) ON DELETE CASCADE
);
