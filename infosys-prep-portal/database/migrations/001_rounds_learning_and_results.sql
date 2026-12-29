USE infosys_prep;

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

ALTER TABLE topics
  ADD COLUMN round_id BIGINT NULL,
  ADD COLUMN level_id BIGINT NULL,
  ADD CONSTRAINT fk_topics_round FOREIGN KEY (round_id) REFERENCES rounds(id),
  ADD CONSTRAINT fk_topics_level FOREIGN KEY (level_id) REFERENCES levels(id);

ALTER TABLE problems
  ADD COLUMN round_id BIGINT NULL,
  ADD COLUMN level_id BIGINT NULL,
  ADD COLUMN core_concept TEXT NULL,
  ADD COLUMN pattern VARCHAR(120) NULL,
  ADD COLUMN common_mistake TEXT NULL,
  ADD COLUMN edge_cases TEXT NULL,
  ADD COLUMN expected_approach TEXT NULL,
  ADD COLUMN brute_force_approach TEXT NULL,
  ADD COLUMN optimized_approach TEXT NULL,
  ADD COLUMN constraints_rationale TEXT NULL,
  ADD COLUMN time_complexity VARCHAR(80) NULL,
  ADD COLUMN space_complexity VARCHAR(80) NULL,
  ADD COLUMN time_limit_ms INT NOT NULL DEFAULT 1000,
  ADD COLUMN memory_limit_mb INT NOT NULL DEFAULT 256,
  ADD COLUMN sample_input TEXT NULL,
  ADD COLUMN sample_output TEXT NULL,
  ADD COLUMN solution_python LONGTEXT NULL,
  ADD COLUMN solution_java LONGTEXT NULL,
  ADD COLUMN solution_cpp LONGTEXT NULL,
  ADD COLUMN solution_javascript LONGTEXT NULL,
  ADD CONSTRAINT fk_problems_round FOREIGN KEY (round_id) REFERENCES rounds(id),
  ADD CONSTRAINT fk_problems_level FOREIGN KEY (level_id) REFERENCES levels(id),
  ADD INDEX idx_problems_round_level (round_id, level_id, is_published),
  ADD INDEX idx_problems_topic_difficulty (topic_id, difficulty, is_published);

ALTER TABLE test_cases
  ADD COLUMN case_type ENUM('sample','visible','hidden','edge') NOT NULL DEFAULT 'hidden',
  ADD INDEX idx_test_cases_problem_visibility (problem_id, is_hidden, case_type);

CREATE TABLE languages (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  slug VARCHAR(30) NOT NULL UNIQUE,
  display_name VARCHAR(60) NOT NULL,
  enabled BOOLEAN NOT NULL DEFAULT TRUE,
  executor_key VARCHAR(60) NOT NULL
);

ALTER TABLE submissions
  ADD COLUMN hidden_total INT NOT NULL DEFAULT 0,
  ADD COLUMN hidden_passed INT NOT NULL DEFAULT 0,
  ADD COLUMN failure_category VARCHAR(40) NULL,
  ADD COLUMN hints_used INT NOT NULL DEFAULT 0,
  ADD COLUMN time_taken_seconds INT NOT NULL DEFAULT 0;

ALTER TABLE interview_questions ADD COLUMN category VARCHAR(80) NULL;

ALTER TABLE user_progress
  ADD COLUMN hints_used INT NOT NULL DEFAULT 0,
  ADD COLUMN time_spent_seconds INT NOT NULL DEFAULT 0;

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