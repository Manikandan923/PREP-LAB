CREATE TABLE IF NOT EXISTS user_profiles (
  user_id BIGINT NOT NULL PRIMARY KEY,
  headline VARCHAR(180) NULL,
  avatar_url VARCHAR(500) NULL,
  phone VARCHAR(40) NULL,
  location VARCHAR(160) NULL,
  education JSON NOT NULL,
  career TEXT NULL,
  technical_skills JSON NOT NULL,
  learning_goals JSON NOT NULL,
  preparation_tracks JSON NOT NULL,
  preferences JSON NOT NULL,
  CONSTRAINT fk_user_profiles_user FOREIGN KEY (user_id)
    REFERENCES users(id) ON DELETE CASCADE
);
