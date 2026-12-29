CREATE TABLE IF NOT EXISTS user_resumes (
  id BIGINT NOT NULL AUTO_INCREMENT PRIMARY KEY,
  user_id BIGINT NOT NULL,
  resume_title VARCHAR(160) NOT NULL DEFAULT 'My Resume',
  template_name VARCHAR(40) NOT NULL DEFAULT 'ats',
  resume_content JSON NOT NULL,
  section_order JSON NOT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  UNIQUE KEY uq_user_resumes_user (user_id),
  CONSTRAINT fk_user_resumes_user FOREIGN KEY (user_id)
    REFERENCES users(id) ON DELETE CASCADE,
  INDEX idx_user_resumes_user (user_id)
) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
