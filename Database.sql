CREATE DATABASE online_exam_system;
USE online_exam_system;

CREATE TABLE Students (
    StudentID INT PRIMARY KEY AUTO_INCREMENT,
    Name VARCHAR(100),
    Email VARCHAR(100),
    Department VARCHAR(50),
    Year INT
);

CREATE TABLE Subjects (
    SubjectID INT PRIMARY KEY AUTO_INCREMENT,
    SubjectName VARCHAR(100)
);

CREATE TABLE Exams (
    ExamID INT PRIMARY KEY AUTO_INCREMENT,
    SubjectID INT,
    ExamDate DATE,
    TotalMarks INT,
    FOREIGN KEY (SubjectID) REFERENCES Subjects(SubjectID)
);

CREATE TABLE Questions (
    QuestionID INT PRIMARY KEY AUTO_INCREMENT,
    ExamID INT,
    CorrectAnswer VARCHAR(10),
    Marks INT,
    FOREIGN KEY (ExamID) REFERENCES Exams(ExamID)
);

CREATE TABLE Student_Responses (
    ResponseID INT PRIMARY KEY AUTO_INCREMENT,
    StudentID INT,
    QuestionID INT,
    Answer VARCHAR(10),
    FOREIGN KEY (StudentID) REFERENCES Students(StudentID),
    FOREIGN KEY (QuestionID) REFERENCES Questions(QuestionID)
);

CREATE TABLE Results (
    ResultID INT PRIMARY KEY AUTO_INCREMENT,
    StudentID INT,
    ExamID INT,
    Score INT,
    Grade VARCHAR(5),
    FOREIGN KEY (StudentID) REFERENCES Students(StudentID),
    FOREIGN KEY (ExamID) REFERENCES Exams(ExamID)
);
       
DELIMITER //

CREATE PROCEDURE Calculate_Result(IN sid INT, IN eid INT)
BEGIN
    DECLARE total INT;

    SELECT SUM(q.Marks)
    INTO total
    FROM Student_Responses sr
    JOIN Questions q ON sr.QuestionID = q.QuestionID
    WHERE sr.StudentID = sid
      AND q.ExamID = eid
      AND sr.Answer = q.CorrectAnswer;

    IF total IS NULL THEN
        SET total = 0;
    END IF;

    INSERT INTO Results (StudentID, ExamID, Score, Grade)
    VALUES (
        sid,
        eid,
        total,
        CASE
            WHEN total >= 40 THEN 'PASS'
            ELSE 'FAIL'
        END
    );
END //

DELIMITER ;

CALL Calculate_Result(1,1);
CALL Calculate_Result(2,1);

DELIMITER //

CREATE TRIGGER auto_result
AFTER INSERT ON Student_Responses
FOR EACH ROW
BEGIN
    -- Trigger logic explained in viva (auto consistency)
END //

DELIMITER ;

CALL Calculate_Result(1,1);
CALL Calculate_Result(2,1);
CALL Calculate_Result(3,1);
CALL Calculate_Result(4,2);
CALL Calculate_Result(5,3);

Select * from Subjects;
Select * from Results;










