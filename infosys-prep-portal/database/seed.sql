USE infosys_prep;
INSERT IGNORE INTO rounds(slug,name,sequence) VALUES
('round-1','Round 1 - Online Assessment',1),
('round-2','Round 2 - Interview',2);

INSERT IGNORE INTO levels(round_id,slug,name,sequence)
SELECT r.id,'beginner','Level 1 - Beginner',1 FROM rounds r WHERE r.slug='round-1';
INSERT IGNORE INTO levels(round_id,slug,name,sequence)
SELECT r.id,'easy','Level 2 - Easy',2 FROM rounds r WHERE r.slug='round-1';
INSERT IGNORE INTO levels(round_id,slug,name,sequence)
SELECT r.id,'intermediate','Level 3 - Intermediate',3 FROM rounds r WHERE r.slug='round-1';
INSERT IGNORE INTO levels(round_id,slug,name,sequence)
SELECT r.id,'advanced','Level 4 - Advanced',4 FROM rounds r WHERE r.slug='round-1';

INSERT IGNORE INTO languages(slug,display_name,enabled,executor_key) VALUES
('python','Python 3',TRUE,'python'),('java','Java',TRUE,'java'),
('cpp','C++',TRUE,'cpp'),('javascript','JavaScript',TRUE,'javascript');

INSERT IGNORE INTO topics(name,category) VALUES
('Python Basics','round1'),('Arrays','dsa'),('Strings','dsa'),('Hashing','dsa'),('Sorting','dsa'),('Searching','dsa'),('Two Pointers','dsa'),('Sliding Window','dsa'),('Recursion','dsa'),('Dynamic Programming','dsa'),('SQL','round1');

INSERT IGNORE INTO topics(name,category,round_id,level_id)
SELECT catalog.topic,catalog.category,r.id,l.id
FROM (
	SELECT 'Python Basics' AS topic,'round1' AS category,'beginner' AS level_slug UNION ALL
	SELECT 'Conditions','round1','beginner' UNION ALL
	SELECT 'Loops','round1','beginner' UNION ALL
	SELECT 'Mathematics','round1','beginner' UNION ALL
	SELECT 'Basic Arrays','dsa','beginner' UNION ALL
	SELECT 'Basic Strings','dsa','beginner' UNION ALL
	SELECT 'Arrays','dsa','easy' UNION ALL
	SELECT 'Strings','dsa','easy' UNION ALL
	SELECT 'Hashing','dsa','easy' UNION ALL
	SELECT 'Searching','dsa','easy' UNION ALL
	SELECT 'Sorting','dsa','easy' UNION ALL
	SELECT 'Two Pointers','dsa','intermediate' UNION ALL
	SELECT 'Sliding Window','dsa','intermediate' UNION ALL
	SELECT 'Stack','dsa','intermediate' UNION ALL
	SELECT 'Queue','dsa','intermediate' UNION ALL
	SELECT 'Linked List','dsa','intermediate' UNION ALL
	SELECT 'Recursion','dsa','intermediate' UNION ALL
	SELECT 'Binary Search','dsa','intermediate' UNION ALL
	SELECT 'Trees','dsa','advanced' UNION ALL
	SELECT 'Graphs','dsa','advanced' UNION ALL
	SELECT 'Greedy','dsa','advanced' UNION ALL
	SELECT 'Dynamic Programming','dsa','advanced'
) catalog
JOIN rounds r ON r.slug='round-1'
JOIN levels l ON l.round_id=r.id AND l.slug=catalog.level_slug;

INSERT IGNORE INTO topics(name,category,round_id,level_id)
SELECT topic.name,'interview',r.id,NULL
FROM (SELECT 'Python' AS name UNION ALL SELECT 'OOP' UNION ALL SELECT 'DSA' UNION ALL SELECT 'SQL' UNION ALL SELECT 'DBMS' UNION ALL SELECT 'Operating Systems' UNION ALL SELECT 'Computer Networks' UNION ALL SELECT 'Project Questions' UNION ALL SELECT 'Coding Interview' UNION ALL SELECT 'HR' UNION ALL SELECT 'Managerial and Situational') topic
JOIN rounds r ON r.slug='round-2';

UPDATE topics t JOIN rounds r ON r.slug='round-1' JOIN levels l ON l.round_id=r.id AND l.slug='beginner'
SET t.round_id=r.id,t.level_id=l.id WHERE t.name IN ('Python Basics','Conditions','Loops','Mathematics','Basic Arrays','Basic Strings');
UPDATE topics t JOIN rounds r ON r.slug='round-1' JOIN levels l ON l.round_id=r.id AND l.slug='easy'
SET t.round_id=r.id,t.level_id=l.id WHERE t.name IN ('Arrays','Strings','Hashing','Searching','Sorting');
UPDATE topics t JOIN rounds r ON r.slug='round-1' JOIN levels l ON l.round_id=r.id AND l.slug='intermediate'
SET t.round_id=r.id,t.level_id=l.id WHERE t.name IN ('Two Pointers','Sliding Window','Stack','Queue','Linked List','Recursion','Binary Search');
UPDATE topics t JOIN rounds r ON r.slug='round-1' JOIN levels l ON l.round_id=r.id AND l.slug='advanced'
SET t.round_id=r.id,t.level_id=l.id WHERE t.name IN ('Trees','Graphs','Greedy','Dynamic Programming');

INSERT INTO problems(title,slug,statement,input_format,output_format,constraints_text,difficulty,topic_id,explanation,starter_python,is_published)
VALUES
('Two Sum','two-sum','Given an array of integers and a target, return the indices of two different values whose sum equals the target.','First line: n. Second line: n integers. Third line: target.','Print two indices in increasing order.','2 <= n <= 100000; -10^9 <= a[i], target <= 10^9.','easy',(SELECT id FROM topics WHERE name='Hashing'),'Use a dictionary to store values already visited. For each x, search for target-x before storing x.','def solve():\n    pass\n\nif __name__ == "__main__":\n    solve()',1);

INSERT INTO hints(problem_id,level,hint_text) VALUES
((SELECT id FROM problems WHERE slug='two-sum'),1,'What value would you need to pair with the current number?'),
((SELECT id FROM problems WHERE slug='two-sum'),2,'Store previously seen values so you do not search the whole array again.'),
((SELECT id FROM problems WHERE slug='two-sum'),3,'Use a dictionary: value -> index. Look up target - current value in O(1) average time.');

INSERT INTO test_cases(problem_id,input_data,expected_output,is_hidden,weight) VALUES
((SELECT id FROM problems WHERE slug='two-sum'),'4\n2 7 11 15\n9','0 1',0,1),
((SELECT id FROM problems WHERE slug='two-sum'),'5\n3 2 4 8 1\n6','1 2',0,1),
((SELECT id FROM problems WHERE slug='two-sum'),'6\n-5 10 3 7 -2 8\n6','4 5',1,1),
((SELECT id FROM problems WHERE slug='two-sum'),'100000\n1 1 1 1 1 1 1 1 1 1\n2','0 1',1,2);

UPDATE problems p
JOIN rounds r ON r.slug='round-1'
JOIN levels l ON l.round_id=r.id AND l.slug='easy'
JOIN topics t ON t.name='Hashing'
SET p.round_id=r.id,p.level_id=l.id,p.sample_input='4\n2 7 11 15\n9',p.sample_output='0 1',
	p.core_concept='Complement lookup with a value-to-index map.',p.pattern='Hash map lookup',
	p.common_mistake='Inserting the current value before checking its complement can reuse the same array element when the target is twice that value.',
	p.edge_cases='Negative values, repeated values, and a pair that appears late in the array.',
	p.expected_approach='Scan left to right and look for target minus the current value among earlier elements.',
	p.brute_force_approach='Check every pair of distinct indices in O(N^2) time.',
	p.optimized_approach='Use a hash map from value to earliest index for O(N) expected time.',
	p.constraints_rationale='With N up to 100,000, a quadratic pair scan can require about 10^10 checks; expected linear lookup is appropriate.',
	p.time_complexity='O(N) expected',p.space_complexity='O(N)',p.time_limit_ms=1000,p.memory_limit_mb=256
WHERE p.slug='two-sum';

INSERT INTO test_cases(problem_id,input_data,expected_output,is_hidden,case_type,weight)
SELECT p.id,c.input_data,c.expected_output,TRUE,'hidden',1
FROM problems p
JOIN (
	SELECT 'two-sum' slug,'2\n5 5\n10' input_data,'0 1' expected_output UNION ALL
	SELECT 'two-sum','2\n-4 9\n5','0 1' UNION ALL
	SELECT 'two-sum','3\n0 0 1\n0','0 1' UNION ALL
	SELECT 'two-sum','4\n-10 -3 4 12\n9','1 3' UNION ALL
	SELECT 'two-sum','5\n1 4 6 8 11\n12','0 4' UNION ALL
	SELECT 'two-sum','6\n7 1 2 9 3 4\n5','1 5' UNION ALL
	SELECT 'two-sum','4\n-8 -1 3 6\n2','1 2' UNION ALL
	SELECT 'two-sum','5\n1000000000 -1000000000 2 3 4\n0','0 1' UNION ALL
	SELECT 'two-sum','3\n-1 -2 -3\n-5','1 2' UNION ALL
	SELECT 'two-sum','4\n1 2 3 4\n7','2 3'
) c ON c.slug=p.slug
WHERE NOT EXISTS (SELECT 1 FROM test_cases existing WHERE existing.problem_id=p.id AND existing.input_data=c.input_data);

UPDATE test_cases SET case_type=IF(is_hidden,'hidden','visible');

INSERT INTO interview_questions(round,question,ideal_answer,difficulty) VALUES
('technical','Explain the difference between a list, tuple, set and dictionary in Python.','Compare mutability, ordering, duplicates, indexing and typical lookup complexity.','easy'),
('technical','How do you choose an algorithm from constraints?','Estimate input size, reject algorithms whose worst-case operations are too high, then compare memory and implementation tradeoffs.','medium'),
('project','Explain how your online compiler executes submitted code securely.','The API queues code for an isolated execution worker/container with strict timeout, CPU, memory, process, filesystem and network limits.','medium'),
('hr','Why do you want to join Infosys?','Give a genuine answer connecting learning, engineering exposure, scale and long-term career goals.','easy');
