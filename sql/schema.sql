CREATE DATABASE IF NOT EXISTS student_db;
USE student_db;

DROP TABLE IF EXISTS students;

CREATE TABLE students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    school VARCHAR(5),
    gender CHAR(1),
    age INT,
    study_time INT,
    failures INT,
    school_support VARCHAR(3),
    family_support VARCHAR(3),
    paid_classes VARCHAR(3),
    activities VARCHAR(3),
    internet VARCHAR(3),
    romantic VARCHAR(3),
    health INT,
    absences INT,
    mid_score INT,
    final_score INT
);

CREATE INDEX idx_final_score ON students(final_score);
CREATE INDEX idx_internet ON students(internet);
CREATE INDEX idx_school ON students(school);
