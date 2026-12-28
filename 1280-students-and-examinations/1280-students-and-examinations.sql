-- Write your PostgreSQL query statement below
select students.student_id as student_id, student_name, subjects.subject_name as subject_name,count(examinations.subject_name) as attended_exams from students cross join subjects
left outer join examinations
on examinations.subject_name=subjects.subject_name
and students.student_id=examinations.student_id
group by students.student_id,students.student_name,subjects.subject_name
order by students.student_id,subjects.subject_name