USE infosys_prep;

ALTER TABLE problems
  MODIFY COLUMN difficulty ENUM('easy','medium','hard','advanced') NOT NULL;
