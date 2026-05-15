
CREATE DATABASE PakistaniAcademicManagement;
GO

USE PakistaniAcademicManagement;
GO

-- =============================================
-- 1. CREATE TABLES
-- =============================================

-- 1. ACADEMIC_YEAR Table
CREATE TABLE AcademicYear (
    AcademicYearID NVARCHAR(10) PRIMARY KEY,
    YearName NVARCHAR(50) NOT NULL,
    StartDate DATE NOT NULL,
    EndDate DATE NOT NULL,
    Status NVARCHAR(20) DEFAULT 'Active',
    CreatedDate DATETIME DEFAULT GETDATE()
);
GO

-- 2. CLASS Table
CREATE TABLE Class (
    ClassID NVARCHAR(10) PRIMARY KEY,
    ClassName NVARCHAR(50) NOT NULL,
    Level NVARCHAR(20) NOT NULL,
    Description NVARCHAR(200),
    MinAge INT,
    MaxAge INT,
    TotalSeats INT DEFAULT 40,
    CurrentEnrollment INT DEFAULT 0,
    MonthlyFee DECIMAL(10,2),
    AnnualFee DECIMAL(10,2),
    CreatedBy NVARCHAR(50),
    CreatedDate DATETIME DEFAULT GETDATE(),
    
    CONSTRAINT CHK_Class_Age CHECK (MinAge <= MaxAge),
    CONSTRAINT CHK_Class_Enrollment CHECK (CurrentEnrollment <= TotalSeats),
    CONSTRAINT CHK_Class_Fees CHECK (MonthlyFee >= 0 AND AnnualFee >= 0)
);
GO

-- 3. SECTION Table
CREATE TABLE Section (
    SectionID NVARCHAR(10) PRIMARY KEY,
    ClassID NVARCHAR(10) NOT NULL,
    SectionName NVARCHAR(50) NOT NULL,
    SectionCode NVARCHAR(5),
    ClassTeacherID NVARCHAR(10),
    RoomNumber NVARCHAR(20),
    MaxStudents INT DEFAULT 40,
    CurrentStudents INT DEFAULT 0,
    
    CONSTRAINT CHK_Section_Students CHECK (CurrentStudents <= MaxStudents)
);
GO

-- 4. STUDENT Table
CREATE TABLE Student (
    StudentID NVARCHAR(10) PRIMARY KEY,
    FirstName NVARCHAR(50) NOT NULL,
    LastName NVARCHAR(50) NOT NULL,
    FullName AS (FirstName + ' ' + LastName),
    CNIC NVARCHAR(15) UNIQUE,
    DateOfBirth DATE NOT NULL,
    Gender NVARCHAR(10) CHECK (Gender IN ('Male', 'Female')),
    BloodGroup NVARCHAR(5),
    Nationality NVARCHAR(50) DEFAULT 'Pakistani',
    Religion NVARCHAR(50),
    Domicile NVARCHAR(50),
    Address NVARCHAR(200) NOT NULL,
    City NVARCHAR(50) NOT NULL,
    Province NVARCHAR(50) NOT NULL,
    PostalCode NVARCHAR(10),
    Phone NVARCHAR(20),
    Email NVARCHAR(100),
    DateOfAdmission DATE NOT NULL,
    ClassID NVARCHAR(10),
    SectionID NVARCHAR(10),
    RollNumber INT,
    Status NVARCHAR(20) DEFAULT 'Active' CHECK (Status IN ('Active', 'Inactive', 'Graduated', 'Transferred', 'Expelled')),
    PreviousSchool NVARCHAR(200),
    AdmissionType NVARCHAR(20) DEFAULT 'Regular',
    MedicalConditions NVARCHAR(500),
    Allergies NVARCHAR(500),
    EmergencyContactName NVARCHAR(100),
    EmergencyContactPhone NVARCHAR(20),
    CreatedDate DATETIME DEFAULT GETDATE(),
    
    CONSTRAINT CHK_Student_Age CHECK (DATEDIFF(YEAR, DateOfBirth, GETDATE()) BETWEEN 3 AND 25),
    CONSTRAINT CHK_Student_CNIC CHECK (LEN(CNIC) = 13 OR CNIC IS NULL),
    CONSTRAINT CHK_Student_Email CHECK (Email LIKE '%@%.%' OR Email IS NULL)
);
GO

-- 5. GUARDIAN Table
CREATE TABLE Guardian (
    GuardianID NVARCHAR(10) PRIMARY KEY,
    StudentID NVARCHAR(10) NOT NULL,
    Name NVARCHAR(100) NOT NULL,
    Relationship NVARCHAR(50) NOT NULL,
    CNIC NVARCHAR(15) UNIQUE,
    Occupation NVARCHAR(100),
    Organization NVARCHAR(100),
    Designation NVARCHAR(100),
    MonthlyIncome DECIMAL(12,2),
    Phone NVARCHAR(20) NOT NULL,
    AlternatePhone NVARCHAR(20),
    Email NVARCHAR(100),
    WhatsAppNumber NVARCHAR(20),
    Address NVARCHAR(200),
    IsPrimaryGuardian BIT DEFAULT 1,
    CreatedDate DATETIME DEFAULT GETDATE()
);
GO

-- 6. TEACHER Table
CREATE TABLE Teacher (
    TeacherID NVARCHAR(10) PRIMARY KEY,
    FirstName NVARCHAR(50) NOT NULL,
    LastName NVARCHAR(50) NOT NULL,
    FullName AS (FirstName + ' ' + LastName),
    CNIC NVARCHAR(15) UNIQUE NOT NULL,
    DateOfBirth DATE,
    Gender NVARCHAR(10) CHECK (Gender IN ('Male', 'Female')),
    Qualification NVARCHAR(200) NOT NULL,
    Specialization NVARCHAR(200) NOT NULL,
    Designation NVARCHAR(50) DEFAULT 'Teacher',
    JoiningDate DATE NOT NULL,
    ExperienceYears INT,
    Phone NVARCHAR(20) NOT NULL,
    AlternatePhone NVARCHAR(20),
    Email NVARCHAR(100) NOT NULL,
    EmergencyContact NVARCHAR(20),
    Address NVARCHAR(200),
    City NVARCHAR(50),
    Province NVARCHAR(50),
    BloodGroup NVARCHAR(5),
    BankAccountNumber NVARCHAR(30),
    BankName NVARCHAR(100),
    Salary DECIMAL(10,2),
    Status NVARCHAR(20) DEFAULT 'Active' CHECK (Status IN ('Active', 'Inactive', 'Retired', 'Resigned')),
    CreatedDate DATETIME DEFAULT GETDATE(),
    
    CONSTRAINT CHK_Teacher_CNIC CHECK (LEN(CNIC) = 13),
    CONSTRAINT CHK_Teacher_Email CHECK (Email LIKE '%@%.%'),
    CONSTRAINT CHK_Teacher_Salary CHECK (Salary >= 0),
    CONSTRAINT CHK_Teacher_Age CHECK (DATEDIFF(YEAR, DateOfBirth, GETDATE()) >= 21)
);
GO

-- 7. SUBJECT Table
CREATE TABLE Subject (
    SubjectID NVARCHAR(10) PRIMARY KEY,
    SubjectCode NVARCHAR(20) UNIQUE NOT NULL,
    SubjectName NVARCHAR(100) NOT NULL,
    Description NVARCHAR(500),
    SubjectType NVARCHAR(20) DEFAULT 'Compulsory',
    Category NVARCHAR(50),
    MinPassingMarks INT DEFAULT 33,
    TotalMarks INT DEFAULT 100,
    IsLabSubject BIT DEFAULT 0,
    CreatedDate DATETIME DEFAULT GETDATE(),
    
    CONSTRAINT CHK_Subject_Marks CHECK (MinPassingMarks <= TotalMarks AND MinPassingMarks >= 0),
    CONSTRAINT CHK_Subject_TotalMarks CHECK (TotalMarks > 0)
);
GO

-- 8. CLASS_SUBJECT Table (Bridge Table)
CREATE TABLE Class_Subject (
    ClassID NVARCHAR(10) NOT NULL,
    SubjectID NVARCHAR(10) NOT NULL,
    IsCompulsory BIT DEFAULT 1,
    WeeklyPeriods INT DEFAULT 5,
    AcademicYear NVARCHAR(10),
    PRIMARY KEY (ClassID, SubjectID)
);
GO

-- 9. TEACHER_ASSIGNMENT Table
CREATE TABLE Teacher_Assignment (
    AssignmentID NVARCHAR(15) PRIMARY KEY,
    TeacherID NVARCHAR(10) NOT NULL,
    SubjectID NVARCHAR(10) NOT NULL,
    ClassID NVARCHAR(10) NOT NULL,
    SectionID NVARCHAR(10) NOT NULL,
    AcademicYear NVARCHAR(10) NOT NULL,
    IsClassTeacher BIT DEFAULT 0,
    AssignmentDate DATE DEFAULT GETDATE(),
    Status NVARCHAR(20) DEFAULT 'Active',
    CreatedBy NVARCHAR(50)
);
GO

-- 10. EXAM Table
CREATE TABLE Exam (
    ExamID NVARCHAR(10) PRIMARY KEY,
    ExamName NVARCHAR(100) NOT NULL,
    ExamType NVARCHAR(30) DEFAULT 'Regular',
    ClassID NVARCHAR(10),
    ExamDate DATE NOT NULL,
    StartTime TIME,
    EndTime TIME,
    TotalMarks INT NOT NULL,
    PassingMarks INT,
    AcademicYear NVARCHAR(10) NOT NULL,
    ConductedBy NVARCHAR(100),
    Status NVARCHAR(20) DEFAULT 'Scheduled',
    Remarks NVARCHAR(200),
    CreatedDate DATETIME DEFAULT GETDATE(),
    
    CONSTRAINT CHK_Exam_Marks CHECK (PassingMarks <= TotalMarks),
    CONSTRAINT CHK_Exam_Date CHECK (ExamDate >= '2000-01-01'),
    CONSTRAINT CHK_Exam_Time CHECK (StartTime < EndTime OR StartTime IS NULL OR EndTime IS NULL)
);
GO

-- 11. GRADE Table
CREATE TABLE Grade (
    GradeID INT IDENTITY(1,1) PRIMARY KEY,
    StudentID NVARCHAR(10) NOT NULL,
    SubjectID NVARCHAR(10) NOT NULL,
    ExamID NVARCHAR(10) NOT NULL,
    ClassID NVARCHAR(10) NOT NULL,
    SectionID NVARCHAR(10) NOT NULL,
    MarksObtained INT NOT NULL,
    TotalMarks INT NOT NULL,
    Percentage AS (CAST(MarksObtained AS FLOAT) / CAST(TotalMarks AS FLOAT) * 100),
    Grade NVARCHAR(2),
    GradePoints DECIMAL(3,2),
    Remarks NVARCHAR(200),
    IsPassed BIT,
    EnteredBy NVARCHAR(50),
    EnteredDate DATETIME DEFAULT GETDATE(),
    
    CONSTRAINT CHK_Grade_Marks CHECK (MarksObtained <= TotalMarks AND MarksObtained >= 0),
    CONSTRAINT CHK_Grade_TotalMarks CHECK (TotalMarks > 0)
);
GO

-- 12. ATTENDANCE Table
CREATE TABLE Attendance (
    AttendanceID INT IDENTITY(1,1) PRIMARY KEY,
    StudentID NVARCHAR(10) NOT NULL,
    ClassID NVARCHAR(10) NOT NULL,
    SectionID NVARCHAR(10) NOT NULL,
    AttendanceDate DATE NOT NULL,
    Status NVARCHAR(10) CHECK (Status IN ('Present', 'Absent', 'Leave', 'Late')),
    Remarks NVARCHAR(200),
    RecordedBy NVARCHAR(50)
);
GO

-- 13. FEE Table
CREATE TABLE Fee (
    FeeID INT IDENTITY(1,1) PRIMARY KEY,
    StudentID NVARCHAR(10) NOT NULL,
    ClassID NVARCHAR(10) NOT NULL,
    FeeType NVARCHAR(50) NOT NULL,
    Amount DECIMAL(10,2) NOT NULL,
    DueDate DATE NOT NULL,
    PaidAmount DECIMAL(10,2) DEFAULT 0,
    PaymentDate DATE,
    PaymentMode NVARCHAR(20),
    TransactionID NVARCHAR(50),
    Status NVARCHAR(20) DEFAULT 'Pending',
    ReceiptNumber NVARCHAR(20),
    CollectedBy NVARCHAR(50),
    Remarks NVARCHAR(200),
    
    CONSTRAINT CHK_Fee_Amounts CHECK (PaidAmount <= Amount AND PaidAmount >= 0),
    CONSTRAINT CHK_Fee_Amount CHECK (Amount > 0),
    CONSTRAINT CHK_Fee_DueDate CHECK (DueDate >= '2000-01-01')
);
GO

-- 14. USERS Table (For Frontend Login)
CREATE TABLE Users (
    UserID INT IDENTITY(1,1) PRIMARY KEY,
    Username NVARCHAR(50) UNIQUE NOT NULL,
    PasswordHash NVARCHAR(255) NOT NULL,
    Email NVARCHAR(100) UNIQUE,
    UserType NVARCHAR(20) CHECK (UserType IN ('Admin', 'Teacher', 'Accountant', 'Principal')),
    AssociatedID NVARCHAR(10),
    IsActive BIT DEFAULT 1,
    LastLogin DATETIME,
    CreatedDate DATETIME DEFAULT GETDATE()
);
GO

-- 15. SYSTEM SETTINGS Table
CREATE TABLE SystemSettings (
    SettingID INT IDENTITY(1,1) PRIMARY KEY,
    SettingKey NVARCHAR(100) UNIQUE NOT NULL,
    SettingValue NVARCHAR(MAX),
    SettingType NVARCHAR(50),
    Category NVARCHAR(50),
    Description NVARCHAR(500),
    LastModified DATETIME DEFAULT GETDATE()
);
GO

-- =============================================
-- 2. CREATE FOREIGN KEYS
-- =============================================

-- SECTION references CLASS
ALTER TABLE Section
ADD CONSTRAINT FK_Section_Class FOREIGN KEY (ClassID) 
    REFERENCES Class(ClassID) ON DELETE NO ACTION ON UPDATE NO ACTION;
GO

-- STUDENT references
ALTER TABLE Student
ADD CONSTRAINT FK_Student_Class FOREIGN KEY (ClassID) 
    REFERENCES Class(ClassID) ON DELETE NO ACTION ON UPDATE NO ACTION,
CONSTRAINT FK_Student_Section FOREIGN KEY (SectionID) 
    REFERENCES Section(SectionID) ON DELETE NO ACTION ON UPDATE NO ACTION;
GO

-- GUARDIAN references STUDENT
ALTER TABLE Guardian
ADD CONSTRAINT FK_Guardian_Student FOREIGN KEY (StudentID) 
    REFERENCES Student(StudentID) ON DELETE CASCADE ON UPDATE CASCADE;
GO

-- CLASS_SUBJECT references
ALTER TABLE Class_Subject
ADD CONSTRAINT FK_ClassSubject_Class FOREIGN KEY (ClassID) 
    REFERENCES Class(ClassID) ON DELETE CASCADE ON UPDATE CASCADE,
CONSTRAINT FK_ClassSubject_Subject FOREIGN KEY (SubjectID) 
    REFERENCES Subject(SubjectID) ON DELETE CASCADE ON UPDATE CASCADE;
GO

-- TEACHER_ASSIGNMENT references
ALTER TABLE Teacher_Assignment
ADD CONSTRAINT FK_TeacherAssignment_Teacher FOREIGN KEY (TeacherID) 
    REFERENCES Teacher(TeacherID) ON DELETE CASCADE ON UPDATE CASCADE,
CONSTRAINT FK_TeacherAssignment_Subject FOREIGN KEY (SubjectID) 
    REFERENCES Subject(SubjectID) ON DELETE CASCADE ON UPDATE CASCADE,
CONSTRAINT FK_TeacherAssignment_Class FOREIGN KEY (ClassID) 
    REFERENCES Class(ClassID) ON DELETE NO ACTION ON UPDATE NO ACTION,
CONSTRAINT FK_TeacherAssignment_Section FOREIGN KEY (SectionID) 
    REFERENCES Section(SectionID) ON DELETE NO ACTION ON UPDATE NO ACTION;
GO

-- EXAM references CLASS
ALTER TABLE Exam
ADD CONSTRAINT FK_Exam_Class FOREIGN KEY (ClassID) 
    REFERENCES Class(ClassID) ON DELETE NO ACTION ON UPDATE NO ACTION;
GO

-- GRADE references
ALTER TABLE Grade
ADD CONSTRAINT FK_Grade_Student FOREIGN KEY (StudentID) 
    REFERENCES Student(StudentID) ON DELETE CASCADE ON UPDATE CASCADE,
CONSTRAINT FK_Grade_Subject FOREIGN KEY (SubjectID) 
    REFERENCES Subject(SubjectID) ON DELETE NO ACTION ON UPDATE NO ACTION,
CONSTRAINT FK_Grade_Exam FOREIGN KEY (ExamID) 
    REFERENCES Exam(ExamID) ON DELETE NO ACTION ON UPDATE NO ACTION,
CONSTRAINT FK_Grade_Class FOREIGN KEY (ClassID) 
    REFERENCES Class(ClassID) ON DELETE NO ACTION ON UPDATE NO ACTION,
CONSTRAINT FK_Grade_Section FOREIGN KEY (SectionID) 
    REFERENCES Section(SectionID) ON DELETE NO ACTION ON UPDATE NO ACTION;
GO

-- ATTENDANCE references
ALTER TABLE Attendance
ADD CONSTRAINT FK_Attendance_Student FOREIGN KEY (StudentID) 
    REFERENCES Student(StudentID) ON DELETE NO ACTION ON UPDATE NO ACTION,
CONSTRAINT FK_Attendance_Class FOREIGN KEY (ClassID) 
    REFERENCES Class(ClassID) ON DELETE NO ACTION ON UPDATE NO ACTION,
CONSTRAINT FK_Attendance_Section FOREIGN KEY (SectionID) 
    REFERENCES Section(SectionID) ON DELETE NO ACTION ON UPDATE NO ACTION;
GO

-- FEE references
ALTER TABLE Fee
ADD CONSTRAINT FK_Fee_Student FOREIGN KEY (StudentID) 
    REFERENCES Student(StudentID) ON DELETE NO ACTION ON UPDATE NO ACTION,
CONSTRAINT FK_Fee_Class FOREIGN KEY (ClassID) 
    REFERENCES Class(ClassID) ON DELETE NO ACTION ON UPDATE NO ACTION;
GO

-- =============================================
-- 3. CREATE INDEXES
-- =============================================

CREATE INDEX IX_Student_Class ON Student(ClassID);
CREATE INDEX IX_Student_Section ON Student(SectionID);
CREATE INDEX IX_Student_Status ON Student(Status);
CREATE INDEX IX_Teacher_Status ON Teacher(Status);
CREATE INDEX IX_Grade_Student ON Grade(StudentID);
CREATE INDEX IX_Grade_Exam ON Grade(ExamID);
CREATE INDEX IX_Attendance_Date ON Attendance(AttendanceDate);
CREATE INDEX IX_Fee_Status ON Fee(Status);
CREATE INDEX IX_Fee_DueDate ON Fee(DueDate);
CREATE INDEX IX_Users_Username ON Users(Username);
CREATE INDEX IX_Users_UserType ON Users(UserType);
GO


-- 1. PROCEDURES

CREATE PROCEDURE sp_TransferStudent
    @StudentID NVARCHAR(10),
    @NewClassID NVARCHAR(10),
    @NewSectionID NVARCHAR(10),
    @NewRollNumber INT,
    @TransferDate DATE,
    @TransferReason NVARCHAR(200),
    @ResultMessage NVARCHAR(500) OUTPUT,
    @ResultCode INT OUTPUT
AS
BEGIN
    SET NOCOUNT ON;
    
    BEGIN TRY
        BEGIN TRANSACTION;
        
        IF NOT EXISTS (SELECT 1 FROM Student WHERE StudentID = @StudentID AND Status = 'Active')
        BEGIN
            SET @ResultCode = 1;
            SET @ResultMessage = 'Student not found or is not active';
            ROLLBACK TRANSACTION;
            RETURN;
        END
        
        IF NOT EXISTS (SELECT 1 FROM Class WHERE ClassID = @NewClassID)
        BEGIN
            SET @ResultCode = 1;
            SET @ResultMessage = 'New class does not exist';
            ROLLBACK TRANSACTION;
            RETURN;
        END
        
        IF NOT EXISTS (SELECT 1 FROM Section WHERE SectionID = @NewSectionID AND ClassID = @NewClassID)
        BEGIN
            SET @ResultCode = 1;
            SET @ResultMessage = 'New section does not exist for this class';
            ROLLBACK TRANSACTION;
            RETURN;
        END
        
        IF EXISTS (SELECT 1 FROM Student WHERE ClassID = @NewClassID AND SectionID = @NewSectionID 
                   AND RollNumber = @NewRollNumber AND StudentID != @StudentID)
        BEGIN
            SET @ResultCode = 1;
            SET @ResultMessage = 'Roll number already exists in new class/section';
            ROLLBACK TRANSACTION;
            RETURN;
        END
        
        DECLARE @OldClassID NVARCHAR(10), @OldSectionID NVARCHAR(10);
        SELECT @OldClassID = ClassID, @OldSectionID = SectionID 
        FROM Student WHERE StudentID = @StudentID;
        
        UPDATE Student 
        SET 
            ClassID = @NewClassID,
            SectionID = @NewSectionID,
            RollNumber = @NewRollNumber
        WHERE StudentID = @StudentID;
        
        EXEC sp_UpdateEnrollmentCounts @ClassID = @OldClassID;
        EXEC sp_UpdateEnrollmentCounts @ClassID = @NewClassID;
        EXEC sp_UpdateEnrollmentCounts @SectionID = @OldSectionID;
        EXEC sp_UpdateEnrollmentCounts @SectionID = @NewSectionID;
        
        COMMIT TRANSACTION;
        
        SET @ResultCode = 0;
        SET @ResultMessage = 'Student transferred successfully from ' + @OldClassID + ' to ' + @NewClassID;
        
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;
        
        SET @ResultCode = 1;
        SET @ResultMessage = 'Transfer failed: ' + ERROR_MESSAGE();
    END CATCH
END;
GO

CREATE PROCEDURE sp_GenerateReportCard
    @StudentID NVARCHAR(10),
    @ExamID NVARCHAR(10) = NULL,
    @AcademicYear NVARCHAR(10) = NULL,
    @IncludeDetails BIT = 1
AS
BEGIN
    SET NOCOUNT ON;
    
    IF @ExamID IS NULL
    BEGIN
        SELECT TOP 1 @ExamID = ExamID 
        FROM Exam 
        WHERE ClassID = (SELECT ClassID FROM Student WHERE StudentID = @StudentID)
        ORDER BY ExamDate DESC;
    END
    
    IF @AcademicYear IS NULL
    BEGIN
        SELECT TOP 1 @AcademicYear = SettingValue 
        FROM SystemSettings 
        WHERE SettingKey = 'academic_year';
    END
    
    SELECT 
        s.StudentID,
        s.FullName,
        s.FatherName,
        s.DateOfBirth,
        s.RollNumber,
        c.ClassName,
        sec.SectionName,
        ay.YearName AS AcademicYear,
        e.ExamName,
        e.ExamDate,
        e.TotalMarks AS ExamTotalMarks
    FROM Student s
    INNER JOIN Class c ON s.ClassID = c.ClassID
    INNER JOIN Section sec ON s.SectionID = sec.SectionID
    INNER JOIN AcademicYear ay ON @AcademicYear = ay.AcademicYearID
    INNER JOIN Exam e ON e.ExamID = @ExamID
    WHERE s.StudentID = @StudentID;
    
    SELECT 
        sub.SubjectName,
        sub.SubjectCode,
        g.MarksObtained,
        g.TotalMarks,
        g.Percentage,
        g.Grade,
        g.GradePoints,
        g.IsPassed,
        sub.MinPassingMarks
    FROM Grade g
    INNER JOIN Subject sub ON g.SubjectID = sub.SubjectID
    WHERE g.StudentID = @StudentID 
    AND g.ExamID = @ExamID
    ORDER BY sub.SubjectName;
    
    IF @IncludeDetails = 1
    BEGIN
        SELECT 
            COUNT(*) AS TotalSubjects,
            SUM(CASE WHEN IsPassed = 1 THEN 1 ELSE 0 END) AS PassedSubjects,
            SUM(CASE WHEN IsPassed = 0 THEN 1 ELSE 0 END) AS FailedSubjects,
            AVG(Percentage) AS AveragePercentage,
            AVG(GradePoints) AS AverageGradePoints,
            SUM(MarksObtained) AS TotalObtainedMarks,
            SUM(TotalMarks) AS TotalPossibleMarks,
            (SUM(MarksObtained) * 100.0 / NULLIF(SUM(TotalMarks), 0)) AS OverallPercentage
        FROM Grade
        WHERE StudentID = @StudentID AND ExamID = @ExamID;
        
        SELECT 
            COUNT(*) AS TotalDays,
            SUM(CASE WHEN Status = 'Present' THEN 1 ELSE 0 END) AS PresentDays,
            SUM(CASE WHEN Status = 'Absent' THEN 1 ELSE 0 END) AS AbsentDays,
            SUM(CASE WHEN Status = 'Leave' THEN 1 ELSE 0 END) AS LeaveDays,
            SUM(CASE WHEN Status = 'Late' THEN 1 ELSE 0 END) AS LateDays,
            (SUM(CASE WHEN Status = 'Present' THEN 1 ELSE 0 END) * 100.0 / NULLIF(COUNT(*), 0)) AS AttendancePercentage
        FROM Attendance
        WHERE StudentID = @StudentID 
        AND AttendanceDate BETWEEN 
            (SELECT StartDate FROM AcademicYear WHERE AcademicYearID = @AcademicYear) 
            AND (SELECT EndDate FROM AcademicYear WHERE AcademicYearID = @AcademicYear);
    END
END;
GO

CREATE PROCEDURE sp_CalculateTeacherWorkload
    @TeacherID NVARCHAR(10) = NULL,
    @AcademicYear NVARCHAR(10) = NULL
AS
BEGIN
    SET NOCOUNT ON;
    
    IF @AcademicYear IS NULL
    BEGIN
        SELECT TOP 1 @AcademicYear = SettingValue 
        FROM SystemSettings 
        WHERE SettingKey = 'academic_year';
    END
    
    IF @TeacherID IS NOT NULL
    BEGIN
        SELECT 
            t.TeacherID,
            t.FullName,
            t.Designation,
            t.Specialization,
            t.Phone,
            t.Email
        FROM Teacher t
        WHERE t.TeacherID = @TeacherID;
        
        SELECT 
            ta.AssignmentID,
            c.ClassName,
            sec.SectionName,
            s.SubjectName,
            cs.WeeklyPeriods,
            ta.IsClassTeacher,
            ta.AssignmentDate
        FROM Teacher_Assignment ta
        INNER JOIN Class c ON ta.ClassID = c.ClassID
        INNER JOIN Section sec ON ta.SectionID = sec.SectionID
        INNER JOIN Subject s ON ta.SubjectID = s.SubjectID
        INNER JOIN Class_Subject cs ON ta.ClassID = cs.ClassID AND ta.SubjectID = cs.SubjectID
        WHERE ta.TeacherID = @TeacherID 
        AND ta.AcademicYear = @AcademicYear
        AND ta.Status = 'Active'
        ORDER BY c.ClassName, sec.SectionName;
        
        SELECT 
            COUNT(*) AS TotalAssignments,
            SUM(cs.WeeklyPeriods) AS TotalWeeklyPeriods,
            SUM(CASE WHEN ta.IsClassTeacher = 1 THEN 1 ELSE 0 END) AS ClassTeacherCount,
            COUNT(DISTINCT ta.ClassID) AS DistinctClasses,
            COUNT(DISTINCT ta.SectionID) AS DistinctSections
        FROM Teacher_Assignment ta
        INNER JOIN Class_Subject cs ON ta.ClassID = cs.ClassID AND ta.SubjectID = cs.SubjectID
        WHERE ta.TeacherID = @TeacherID 
        AND ta.AcademicYear = @AcademicYear
        AND ta.Status = 'Active';
    END
    ELSE
    BEGIN
        SELECT 
            t.TeacherID,
            t.FullName,
            t.Designation,
            COUNT(ta.AssignmentID) AS TotalAssignments,
            SUM(cs.WeeklyPeriods) AS TotalWeeklyPeriods,
            SUM(CASE WHEN ta.IsClassTeacher = 1 THEN 1 ELSE 0 END) AS ClassTeacherCount
        FROM Teacher t
        LEFT JOIN Teacher_Assignment ta ON t.TeacherID = ta.TeacherID 
            AND ta.AcademicYear = @AcademicYear 
            AND ta.Status = 'Active'
        LEFT JOIN Class_Subject cs ON ta.ClassID = cs.ClassID AND ta.SubjectID = cs.SubjectID
        WHERE t.Status = 'Active'
        GROUP BY t.TeacherID, t.FullName, t.Designation
        ORDER BY t.FullName;
    END
END;
GO

CREATE PROCEDURE sp_GenerateFeeDueReport
    @ClassID NVARCHAR(10) = NULL,
    @FeeType NVARCHAR(50) = NULL,
    @DueDateFrom DATE = NULL,
    @DueDateTo DATE = NULL,
    @Status NVARCHAR(20) = 'Pending'
AS
BEGIN
    SET NOCOUNT ON;
    
    IF @DueDateFrom IS NULL
        SET @DueDateFrom = DATEADD(MONTH, -3, GETDATE());
    
    IF @DueDateTo IS NULL
        SET @DueDateTo = DATEADD(MONTH, 3, GETDATE());
    
    SELECT 
        s.StudentID,
        s.FullName,
        s.FatherName,
        s.RollNumber,
        c.ClassName,
        sec.SectionName,
        f.FeeType,
        f.Amount,
        f.PaidAmount,
        (f.Amount - f.PaidAmount) AS DueAmount,
        f.DueDate,
        f.Status,
        f.PaymentDate,
        DATEDIFF(DAY, f.DueDate, GETDATE()) AS DaysOverdue,
        g.Name AS GuardianName,
        g.Phone AS GuardianPhone,
        g.Email AS GuardianEmail
    FROM Student s
    INNER JOIN Class c ON s.ClassID = c.ClassID
    INNER JOIN Section sec ON s.SectionID = sec.SectionID
    INNER JOIN Fee f ON s.StudentID = f.StudentID
    LEFT JOIN Guardian g ON s.StudentID = g.StudentID AND g.IsPrimaryGuardian = 1
    WHERE s.Status = 'Active'
    AND f.Status IN ('Pending', 'Partial')
    AND (@ClassID IS NULL OR s.ClassID = @ClassID)
    AND (@FeeType IS NULL OR f.FeeType = @FeeType)
    AND f.DueDate BETWEEN @DueDateFrom AND @DueDateTo
    AND (@Status IS NULL OR f.Status = @Status)
    ORDER BY c.ClassName, sec.SectionName, s.RollNumber, f.DueDate;
    
    SELECT 
        c.ClassName,
        f.FeeType,
        COUNT(*) AS TotalDues,
        SUM(f.Amount) AS TotalAmount,
        SUM(f.PaidAmount) AS TotalPaid,
        SUM(f.Amount - f.PaidAmount) AS TotalDue,
        AVG(DATEDIFF(DAY, f.DueDate, GETDATE())) AS AvgDaysOverdue
    FROM Student s
    INNER JOIN Class c ON s.ClassID = c.ClassID
    INNER JOIN Fee f ON s.StudentID = f.StudentID
    WHERE s.Status = 'Active'
    AND f.Status IN ('Pending', 'Partial')
    AND (@ClassID IS NULL OR s.ClassID = @ClassID)
    AND (@FeeType IS NULL OR f.FeeType = @FeeType)
    AND f.DueDate BETWEEN @DueDateFrom AND @DueDateTo
    GROUP BY c.ClassName, f.FeeType
    ORDER BY c.ClassName, f.FeeType;
END;
GO

CREATE PROCEDURE sp_PromoteStudents
    @FromClassID NVARCHAR(10),
    @ToClassID NVARCHAR(10),
    @AcademicYear NVARCHAR(10),
    @PromotionDate DATE,
    @ResultMessage NVARCHAR(500) OUTPUT,
    @ResultCode INT OUTPUT
AS
BEGIN
    SET NOCOUNT ON;
    
    BEGIN TRY
        BEGIN TRANSACTION;
        
        DECLARE @PromotedCount INT = 0;
        DECLARE @FailedCount INT = 0;
        
        IF NOT EXISTS (SELECT 1 FROM Class WHERE ClassID = @FromClassID)
        BEGIN
            SET @ResultCode = 1;
            SET @ResultMessage = 'Source class does not exist';
            ROLLBACK TRANSACTION;
            RETURN;
        END
        
        IF NOT EXISTS (SELECT 1 FROM Class WHERE ClassID = @ToClassID)
        BEGIN
            SET @ResultCode = 1;
            SET @ResultMessage = 'Destination class does not exist';
            ROLLBACK TRANSACTION;
            RETURN;
        END
        
        DECLARE @AvailableSeats INT;
        SELECT @AvailableSeats = (TotalSeats - CurrentEnrollment)
        FROM Class WHERE ClassID = @ToClassID;
        
        DECLARE @StudentCount INT;
        SELECT @StudentCount = COUNT(*)
        FROM Student 
        WHERE ClassID = @FromClassID 
        AND Status = 'Active';
        
        IF @StudentCount > @AvailableSeats
        BEGIN
            SET @ResultCode = 1;
            SET @ResultMessage = 'Not enough seats in destination class. Available: ' + 
                CAST(@AvailableSeats AS NVARCHAR) + ', Required: ' + CAST(@StudentCount AS NVARCHAR);
            ROLLBACK TRANSACTION;
            RETURN;
        END
        
        DECLARE @DefaultSectionID NVARCHAR(10);
        SELECT TOP 1 @DefaultSectionID = SectionID 
        FROM Section 
        WHERE ClassID = @ToClassID 
        ORDER BY SectionName;
        
        IF @DefaultSectionID IS NULL
        BEGIN
            SET @ResultCode = 1;
            SET @ResultMessage = 'No sections defined for destination class';
            ROLLBACK TRANSACTION;
            RETURN;
        END
        
        CREATE TABLE #PromotionResults (
            StudentID NVARCHAR(10),
            OldRollNumber INT,
            NewRollNumber INT,
            PromotionStatus NVARCHAR(20)
        );
        
        DECLARE @StudentID NVARCHAR(10), @RollNumber INT;
        DECLARE student_cursor CURSOR FOR
        SELECT StudentID, RollNumber
        FROM Student 
        WHERE ClassID = @FromClassID 
        AND Status = 'Active'
        ORDER BY RollNumber;
        
        OPEN student_cursor;
        FETCH NEXT FROM student_cursor INTO @StudentID, @RollNumber;
        
        WHILE @@FETCH_STATUS = 0
        BEGIN
            DECLARE @PassedAll BIT = 1;
            
            IF @PassedAll = 1
            BEGIN
                DECLARE @NewRollNumber INT = @RollNumber;
                
                UPDATE Student 
                SET 
                    ClassID = @ToClassID,
                    SectionID = @DefaultSectionID,
                    RollNumber = @NewRollNumber
                WHERE StudentID = @StudentID;
                
                INSERT INTO #PromotionResults 
                VALUES (@StudentID, @RollNumber, @NewRollNumber, 'Promoted');
                SET @PromotedCount = @PromotedCount + 1;
            END
            ELSE
            BEGIN
                INSERT INTO #PromotionResults 
                VALUES (@StudentID, @RollNumber, NULL, 'Failed - Retain');
                SET @FailedCount = @FailedCount + 1;
            END
            
            FETCH NEXT FROM student_cursor INTO @StudentID, @RollNumber;
        END
        
        CLOSE student_cursor;
        DEALLOCATE student_cursor;
        
        EXEC sp_UpdateEnrollmentCounts @ClassID = @FromClassID;
        EXEC sp_UpdateEnrollmentCounts @ClassID = @ToClassID;
        
        COMMIT TRANSACTION;
        
        SELECT * FROM #PromotionResults;
        
        SET @ResultCode = 0;
        SET @ResultMessage = 'Promotion completed. Promoted: ' + CAST(@PromotedCount AS NVARCHAR) + 
                            ', Failed: ' + CAST(@FailedCount AS NVARCHAR);
        
        DROP TABLE #PromotionResults;
        
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;
        
        SET @ResultCode = 1;
        SET @ResultMessage = 'Promotion failed: ' + ERROR_MESSAGE();
    END CATCH
END;
GO

CREATE PROCEDURE sp_GenerateTimetable
    @ClassID NVARCHAR(10),
    @SectionID NVARCHAR(10),
    @AcademicYear NVARCHAR(10) = NULL
AS
BEGIN
    SET NOCOUNT ON;
    
    IF @AcademicYear IS NULL
    BEGIN
        SELECT TOP 1 @AcademicYear = SettingValue 
        FROM SystemSettings 
        WHERE SettingKey = 'academic_year';
    END
    
    SELECT 
        t.FullName AS ClassTeacher,
        t.Phone AS TeacherPhone,
        t.Email AS TeacherEmail,
        c.ClassName,
        sec.SectionName,
        sec.RoomNumber
    FROM Section sec
    INNER JOIN Class c ON sec.ClassID = c.ClassID
    LEFT JOIN Teacher_Assignment ta ON sec.SectionID = ta.SectionID 
        AND ta.IsClassTeacher = 1 
        AND ta.Status = 'Active'
    LEFT JOIN Teacher t ON ta.TeacherID = t.TeacherID
    WHERE sec.ClassID = @ClassID 
    AND sec.SectionID = @SectionID;
    
    SELECT 
        s.SubjectID,
        s.SubjectName,
        s.SubjectCode,
        cs.WeeklyPeriods,
        STRING_AGG(t.FullName, ', ') AS Teachers
    FROM Class_Subject cs
    INNER JOIN Subject s ON cs.SubjectID = s.SubjectID
    LEFT JOIN Teacher_Assignment ta ON cs.ClassID = ta.ClassID 
        AND cs.SubjectID = ta.SubjectID 
        AND ta.SectionID = @SectionID
        AND ta.Status = 'Active'
        AND ta.AcademicYear = @AcademicYear
    LEFT JOIN Teacher t ON ta.TeacherID = t.TeacherID
    WHERE cs.ClassID = @ClassID
    GROUP BY s.SubjectID, s.SubjectName, s.SubjectCode, cs.WeeklyPeriods
    ORDER BY s.SubjectName;
    
    SELECT 
        e.ExamName,
        e.ExamDate,
        e.StartTime,
        e.EndTime,
        e.TotalMarks,
        e.PassingMarks,
        e.ConductedBy,
        e.Status
    FROM Exam e
    WHERE e.ClassID = @ClassID
    AND e.AcademicYear = @AcademicYear
    AND e.ExamDate >= GETDATE()
    ORDER BY e.ExamDate;
END;
GO

CREATE PROCEDURE sp_SearchStudents
    @SearchTerm NVARCHAR(100) = NULL,
    @ClassID NVARCHAR(10) = NULL,
    @SectionID NVARCHAR(10) = NULL,
    @Gender NVARCHAR(10) = NULL,
    @City NVARCHAR(50) = NULL,
    @Status NVARCHAR(20) = 'Active',
    @AdmissionDateFrom DATE = NULL,
    @AdmissionDateTo DATE = NULL,
    @BloodGroup NVARCHAR(5) = NULL,
    @PageNumber INT = 1,
    @PageSize INT = 20
AS
BEGIN
    SET NOCOUNT ON;
    
    DECLARE @Offset INT = (@PageNumber - 1) * @PageSize;
    
    SELECT COUNT(*) AS TotalCount
    FROM Student s
    WHERE (@SearchTerm IS NULL OR 
           s.FullName LIKE '%' + @SearchTerm + '%' OR
           s.StudentID LIKE '%' + @SearchTerm + '%' OR
           s.FatherName LIKE '%' + @SearchTerm + '%' OR
           s.Phone LIKE '%' + @SearchTerm + '%')
    AND (@ClassID IS NULL OR s.ClassID = @ClassID)
    AND (@SectionID IS NULL OR s.SectionID = @SectionID)
    AND (@Gender IS NULL OR s.Gender = @Gender)
    AND (@City IS NULL OR s.City = @City)
    AND (@Status IS NULL OR s.Status = @Status)
    AND (@AdmissionDateFrom IS NULL OR s.DateOfAdmission >= @AdmissionDateFrom)
    AND (@AdmissionDateTo IS NULL OR s.DateOfAdmission <= @AdmissionDateTo)
    AND (@BloodGroup IS NULL OR s.BloodGroup = @BloodGroup);
    
    SELECT 
        s.StudentID,
        s.FullName,
        s.FatherName,
        s.DateOfBirth,
        s.Gender,
        s.BloodGroup,
        s.City,
        s.Province,
        s.Phone,
        s.Email,
        s.DateOfAdmission,
        c.ClassName,
        sec.SectionName,
        s.RollNumber,
        s.Status,
        g.Name AS GuardianName,
        g.Phone AS GuardianPhone,
        g.Relationship,
        DATEDIFF(YEAR, s.DateOfBirth, GETDATE()) AS Age
    FROM Student s
    LEFT JOIN Class c ON s.ClassID = c.ClassID
    LEFT JOIN Section sec ON s.SectionID = sec.SectionID
    LEFT JOIN Guardian g ON s.StudentID = g.StudentID AND g.IsPrimaryGuardian = 1
    WHERE (@SearchTerm IS NULL OR 
           s.FullName LIKE '%' + @SearchTerm + '%' OR
           s.StudentID LIKE '%' + @SearchTerm + '%' OR
           s.FatherName LIKE '%' + @SearchTerm + '%' OR
           s.Phone LIKE '%' + @SearchTerm + '%')
    AND (@ClassID IS NULL OR s.ClassID = @ClassID)
    AND (@SectionID IS NULL OR s.SectionID = @SectionID)
    AND (@Gender IS NULL OR s.Gender = @Gender)
    AND (@City IS NULL OR s.City = @City)
    AND (@Status IS NULL OR s.Status = @Status)
    AND (@AdmissionDateFrom IS NULL OR s.DateOfAdmission >= @AdmissionDateFrom)
    AND (@AdmissionDateTo IS NULL OR s.DateOfAdmission <= @AdmissionDateTo)
    AND (@BloodGroup IS NULL OR s.BloodGroup = @BloodGroup)
    ORDER BY s.ClassID, s.SectionID, s.RollNumber
    OFFSET @Offset ROWS
    FETCH NEXT @PageSize ROWS ONLY;
END;
GO

CREATE PROCEDURE sp_CalculateMonthlySalary
    @Month INT,
    @Year INT,
    @TeacherID NVARCHAR(10) = NULL
AS
BEGIN
    SET NOCOUNT ON;
    
    IF @Month < 1 OR @Month > 12
    BEGIN
        PRINT 'Invalid month. Must be between 1 and 12.';
        RETURN;
    END
    
    DECLARE @StartDate DATE = DATEFROMPARTS(@Year, @Month, 1);
    DECLARE @EndDate DATE = EOMONTH(@StartDate);
    
    IF @TeacherID IS NOT NULL
    BEGIN
        SELECT 
            t.TeacherID,
            t.FullName,
            t.Designation,
            t.CNIC,
            t.BankAccountNumber,
            t.BankName,
            t.Salary AS MonthlySalary,
            @StartDate AS SalaryMonth,
            t.Phone,
            t.Email
        FROM Teacher t
        WHERE t.TeacherID = @TeacherID AND t.Status = 'Active';
        
        SELECT 
            t.Salary AS BasicSalary,
            0 AS Allowances,
            0 AS Deductions,
            t.Salary AS NetSalary
        FROM Teacher t
        WHERE t.TeacherID = @TeacherID;
    END
    ELSE
    BEGIN
        SELECT 
            t.TeacherID,
            t.FullName,
            t.Designation,
            t.CNIC,
            t.BankAccountNumber,
            t.BankName,
            t.Salary AS MonthlySalary,
            @StartDate AS SalaryMonth,
            t.Phone,
            t.Email,
            t.Salary AS NetSalary
        FROM Teacher t
        WHERE t.Status = 'Active'
        ORDER BY t.FullName;
        
        SELECT 
            COUNT(*) AS TotalTeachers,
            SUM(t.Salary) AS TotalSalaryExpense,
            AVG(t.Salary) AS AverageSalary,
            MIN(t.Salary) AS MinimumSalary,
            MAX(t.Salary) AS MaximumSalary
        FROM Teacher t
        WHERE t.Status = 'Active';
    END
END;
GO

CREATE PROCEDURE sp_GenerateClassPerformanceReport
    @ClassID NVARCHAR(10),
    @ExamID NVARCHAR(10),
    @SubjectID NVARCHAR(10) = NULL
AS
BEGIN
    SET NOCOUNT ON;
    
    SELECT 
        c.ClassName,
        c.Level,
        e.ExamName,
        e.ExamDate,
        e.TotalMarks AS ExamTotalMarks,
        e.PassingMarks AS ExamPassingMarks
    FROM Class c
    CROSS JOIN Exam e
    WHERE c.ClassID = @ClassID AND e.ExamID = @ExamID;
    
    IF @SubjectID IS NOT NULL
    BEGIN
        SELECT 
            s.StudentID,
            s.FullName,
            s.RollNumber,
            sec.SectionName,
            g.MarksObtained,
            g.TotalMarks,
            g.Percentage,
            g.Grade,
            g.GradePoints,
            g.IsPassed,
            RANK() OVER (ORDER BY g.Percentage DESC) AS RankInClass
        FROM Student s
        INNER JOIN Section sec ON s.SectionID = sec.SectionID
        INNER JOIN Grade g ON s.StudentID = g.StudentID
        INNER JOIN Subject sub ON g.SubjectID = sub.SubjectID
        WHERE s.ClassID = @ClassID
        AND g.ExamID = @ExamID
        AND g.SubjectID = @SubjectID
        AND s.Status = 'Active'
        ORDER BY g.Percentage DESC;
        
        SELECT 
            COUNT(*) AS TotalStudents,
            AVG(g.Percentage) AS AveragePercentage,
            MIN(g.Percentage) AS MinimumPercentage,
            MAX(g.Percentage) AS MaximumPercentage,
            SUM(CASE WHEN g.IsPassed = 1 THEN 1 ELSE 0 END) AS PassCount,
            SUM(CASE WHEN g.IsPassed = 0 THEN 1 ELSE 0 END) AS FailCount,
            (SUM(CASE WHEN g.IsPassed = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*)) AS PassPercentage
        FROM Grade g
        INNER JOIN Student s ON g.StudentID = s.StudentID
        WHERE s.ClassID = @ClassID
        AND g.ExamID = @ExamID
        AND g.SubjectID = @SubjectID
        AND s.Status = 'Active';
    END
    ELSE
    BEGIN
        SELECT 
            s.StudentID,
            s.FullName,
            s.RollNumber,
            sec.SectionName,
            COUNT(g.SubjectID) AS SubjectsTaken,
            SUM(g.MarksObtained) AS TotalObtained,
            SUM(g.TotalMarks) AS TotalPossible,
            (SUM(g.MarksObtained) * 100.0 / NULLIF(SUM(g.TotalMarks), 0)) AS OverallPercentage,
            AVG(g.GradePoints) AS AverageGradePoints,
            SUM(CASE WHEN g.IsPassed = 1 THEN 1 ELSE 0 END) AS PassedSubjects,
            SUM(CASE WHEN g.IsPassed = 0 THEN 1 ELSE 0 END) AS FailedSubjects
        FROM Student s
        INNER JOIN Section sec ON s.SectionID = sec.SectionID
        LEFT JOIN Grade g ON s.StudentID = g.StudentID AND g.ExamID = @ExamID
        WHERE s.ClassID = @ClassID
        AND s.Status = 'Active'
        GROUP BY s.StudentID, s.FullName, s.RollNumber, sec.SectionName
        ORDER BY OverallPercentage DESC;
        
        SELECT 
            COUNT(DISTINCT s.StudentID) AS TotalStudents,
            AVG(OverallPercentage) AS ClassAverage,
            MIN(OverallPercentage) AS MinimumPercentage,
            MAX(OverallPercentage) AS MaximumPercentage,
            COUNT(CASE WHEN PassedSubjects = TotalSubjects THEN 1 END) AS StudentsPassedAll,
            (COUNT(CASE WHEN PassedSubjects = TotalSubjects THEN 1 END) * 100.0 / 
                COUNT(DISTINCT s.StudentID)) AS PassAllPercentage
        FROM (
            SELECT 
                s.StudentID,
                (SUM(g.MarksObtained) * 100.0 / NULLIF(SUM(g.TotalMarks), 0)) AS OverallPercentage,
                COUNT(g.SubjectID) AS TotalSubjects,
                SUM(CASE WHEN g.IsPassed = 1 THEN 1 ELSE 0 END) AS PassedSubjects
            FROM Student s
            LEFT JOIN Grade g ON s.StudentID = g.StudentID AND g.ExamID = @ExamID
            WHERE s.ClassID = @ClassID
            AND s.Status = 'Active'
            GROUP BY s.StudentID
        ) AS StudentPerformance;
    END
END;
GO

CREATE PROCEDURE sp_ArchiveOldData
    @ArchiveBeforeDate DATE,
    @ArchiveStudents BIT = 1,
    @ArchiveGrades BIT = 1,
    @ArchiveAttendance BIT = 1,
    @ArchiveFees BIT = 1,
    @CreateBackup BIT = 1,
    @ResultMessage NVARCHAR(500) OUTPUT,
    @ResultCode INT OUTPUT
AS
BEGIN
    SET NOCOUNT ON;
    
    BEGIN TRY
        BEGIN TRANSACTION;
        
        DECLARE @ArchiveLog TABLE (
            TableName NVARCHAR(100),
            ArchivedCount INT,
            OperationDate DATETIME DEFAULT GETDATE()
        );
        
        IF @ArchiveStudents = 1
        BEGIN
            DECLARE @StudentCount INT;
            
            UPDATE Student 
            SET Status = 'Archived'
            WHERE Status IN ('Graduated', 'Transferred', 'Expelled')
            AND DateOfAdmission < @ArchiveBeforeDate;
            
            SET @StudentCount = @@ROWCOUNT;
            INSERT INTO @ArchiveLog VALUES ('Student', @StudentCount);
        END
        
        IF @ArchiveGrades = 1
        BEGIN
            DECLARE @GradeCount INT;
            
            DELETE FROM Grade 
            WHERE EnteredDate < DATEADD(YEAR, -5, GETDATE());
            
            SET @GradeCount = @@ROWCOUNT;
            INSERT INTO @ArchiveLog VALUES ('Grade', @GradeCount);
        END
        
        IF @ArchiveAttendance = 1
        BEGIN
            DECLARE @AttendanceCount INT;
            
            DELETE FROM Attendance 
            WHERE AttendanceDate < DATEADD(YEAR, -3, GETDATE());
            
            SET @AttendanceCount = @@ROWCOUNT;
            INSERT INTO @ArchiveLog VALUES ('Attendance', @AttendanceCount);
        END
        
        IF @ArchiveFees = 1
        BEGIN
            DECLARE @FeeCount INT;
            
            SET @FeeCount = 0;
            INSERT INTO @ArchiveLog VALUES ('Fee', @FeeCount);
        END
        
        IF @CreateBackup = 1
        BEGIN
            INSERT INTO @ArchiveLog VALUES ('Backup', 1);
        END
        
        COMMIT TRANSACTION;
        
        SELECT * FROM @ArchiveLog;
        
        SET @ResultCode = 0;
        SET @ResultMessage = 'Archive completed successfully';
        
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;
        
        SET @ResultCode = 1;
        SET @ResultMessage = 'Archive failed: ' + ERROR_MESSAGE();
    END CATCH
END;
GO

CREATE PROCEDURE sp_UpdateEnrollmentCounts
    @ClassID NVARCHAR(10) = NULL,
    @SectionID NVARCHAR(10) = NULL
AS
BEGIN
    SET NOCOUNT ON;
    
    BEGIN TRY
     
        IF @ClassID IS NOT NULL
        BEGIN
            UPDATE Class 
            SET CurrentEnrollment = (
                SELECT COUNT(*) 
                FROM Student s 
                WHERE s.ClassID = Class.ClassID AND s.Status = 'Active'
            )
            WHERE ClassID = @ClassID;
        END
        ELSE
        BEGIN
       
            UPDATE Class 
            SET CurrentEnrollment = (
                SELECT COUNT(*) 
                FROM Student s 
                WHERE s.ClassID = Class.ClassID AND s.Status = 'Active'
            );
        END
        
     
        IF @SectionID IS NOT NULL
        BEGIN
            UPDATE Section 
            SET CurrentStudents = (
                SELECT COUNT(*) 
                FROM Student s 
                WHERE s.SectionID = Section.SectionID AND s.Status = 'Active'
            )
            WHERE SectionID = @SectionID;
        END
        ELSE
        BEGIN
        
            UPDATE Section 
            SET CurrentStudents = (
                SELECT COUNT(*) 
                FROM Student s 
                WHERE s.SectionID = Section.SectionID AND s.Status = 'Active'
            );
        END
        
    END TRY
    BEGIN CATCH
        THROW;
    END CATCH
END;
GO


CREATE PROCEDURE sp_AddStudentWithGuardian_Transaction
    @StudentID NVARCHAR(10),
    @FirstName NVARCHAR(50),
    @LastName NVARCHAR(50),
    @DateOfBirth DATE,
    @Gender NVARCHAR(10),
    @Address NVARCHAR(200),
    @City NVARCHAR(50),
    @Province NVARCHAR(50),
    @Phone NVARCHAR(20),
    @Email NVARCHAR(100),
    @DateOfAdmission DATE,
    @ClassID NVARCHAR(10),
    @SectionID NVARCHAR(10),
    @RollNumber INT,
    @GuardianName NVARCHAR(100),
    @Relationship NVARCHAR(50),
    @GuardianPhone NVARCHAR(20),
    @GuardianCNIC NVARCHAR(15) = NULL,
    @ResultMessage NVARCHAR(500) OUTPUT,
    @ResultCode INT OUTPUT
AS
BEGIN
    SET NOCOUNT ON;
    
    BEGIN TRY

        IF @ClassID IS NULL OR @SectionID IS NULL
        BEGIN
            SET @ResultCode = 1;
            SET @ResultMessage = 'Class and Section are required';
            RETURN;
        END
        

        IF NOT EXISTS (SELECT 1 FROM Class WHERE ClassID = @ClassID)
        BEGIN
            SET @ResultCode = 1;
            SET @ResultMessage = 'Class does not exist';
            RETURN;
        END
        
        IF NOT EXISTS (SELECT 1 FROM Section WHERE SectionID = @SectionID AND ClassID = @ClassID)
        BEGIN
            SET @ResultCode = 1;
            SET @ResultMessage = 'Section does not exist for this class';
            RETURN;
        END
        
 
        IF EXISTS (SELECT 1 FROM Student WHERE StudentID = @StudentID)
        BEGIN
            SET @ResultCode = 1;
            SET @ResultMessage = 'Student ID already exists';
            RETURN;
        END
        

        IF EXISTS (SELECT 1 FROM Student WHERE ClassID = @ClassID AND SectionID = @SectionID AND RollNumber = @RollNumber)
        BEGIN
            SET @ResultCode = 1;
            SET @ResultMessage = 'Roll number already exists in this class/section';
            RETURN;
        END
        

        INSERT INTO Student (StudentID, FirstName, LastName, DateOfBirth, Gender, 
                           Address, City, Province, Phone, Email, DateOfAdmission, 
                           ClassID, SectionID, RollNumber, Status)
        VALUES (@StudentID, @FirstName, @LastName, @DateOfBirth, @Gender, 
                @Address, @City, @Province, @Phone, @Email, @DateOfAdmission, 
                @ClassID, @SectionID, @RollNumber, 'Active');
    
        DECLARE @GuardianID NVARCHAR(10) = 'G' + RIGHT(@StudentID, 4);
        INSERT INTO Guardian (GuardianID, StudentID, Name, Relationship, 
                            Phone, CNIC, IsPrimaryGuardian)
        VALUES (@GuardianID, @StudentID, @GuardianName, @Relationship, 
                @GuardianPhone, @GuardianCNIC, 1);
        
  
        UPDATE Class 
        SET CurrentEnrollment = (
            SELECT COUNT(*) 
            FROM Student s 
            WHERE s.ClassID = Class.ClassID AND s.Status = 'Active'
        )
        WHERE ClassID = @ClassID;
        
        UPDATE Section 
        SET CurrentStudents = (
            SELECT COUNT(*) 
            FROM Student s 
            WHERE s.SectionID = Section.SectionID AND s.Status = 'Active'
        )
        WHERE SectionID = @SectionID;
        
        SET @ResultCode = 0;
        SET @ResultMessage = 'Student added successfully with ID: ' + @StudentID;
        
    END TRY
    BEGIN CATCH
        SET @ResultCode = 1;
        SET @ResultMessage = 'Error: ' + ERROR_MESSAGE();
    END CATCH
END;
GO


CREATE PROCEDURE sp_ProcessFeePayment
    @StudentID NVARCHAR(10),
    @FeeType NVARCHAR(50),
    @Amount DECIMAL(10,2),
    @PaidAmount DECIMAL(10,2),
    @PaymentMode NVARCHAR(20),
    @CollectedBy NVARCHAR(50),
    @ReceiptNumber NVARCHAR(20) OUTPUT,
    @ResultMessage NVARCHAR(500) OUTPUT,
    @ResultCode INT OUTPUT
AS
BEGIN
    SET NOCOUNT ON;
    
    BEGIN TRY
        BEGIN TRANSACTION;
        

        SET @ReceiptNumber = 'REC' + FORMAT(GETDATE(), 'yyyyMMddHHmmss');
        
  
        DECLARE @ClassID NVARCHAR(10);
        SELECT @ClassID = ClassID FROM Student WHERE StudentID = @StudentID;
        
     
        INSERT INTO Fee (StudentID, ClassID, FeeType, Amount, DueDate, 
                        PaidAmount, PaymentDate, PaymentMode, 
                        Status, ReceiptNumber, CollectedBy)
        VALUES (@StudentID, @ClassID, @FeeType, @Amount, GETDATE(), 
                @PaidAmount, GETDATE(), @PaymentMode, 
                CASE WHEN @PaidAmount >= @Amount THEN 'Paid' ELSE 'Partial' END, 
                @ReceiptNumber, @CollectedBy);
        
        COMMIT TRANSACTION;
        
        SET @ResultCode = 0;
        SET @ResultMessage = 'Fee payment processed successfully. Receipt: ' + @ReceiptNumber;
        
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;
        
        SET @ResultCode = 1;
        SET @ResultMessage = 'Payment failed: ' + ERROR_MESSAGE();
    END CATCH
END;
GO


CREATE PROCEDURE sp_RecordBulkAttendance
    @ClassID NVARCHAR(10),
    @SectionID NVARCHAR(10),
    @AttendanceDate DATE,
    @AttendanceData NVARCHAR(MAX),
    @RecordedBy NVARCHAR(50),
    @ResultMessage NVARCHAR(500) OUTPUT,
    @ResultCode INT OUTPUT
AS
BEGIN
    SET NOCOUNT ON;
    
    BEGIN TRY
        BEGIN TRANSACTION;
        
     
        IF @ClassID IS NULL OR @SectionID IS NULL OR @AttendanceDate IS NULL
        BEGIN
            SET @ResultCode = 1;
            SET @ResultMessage = 'Class, Section, and Date are required';
            ROLLBACK TRANSACTION;
            RETURN;
        END
        
       
        DELETE FROM Attendance 
        WHERE ClassID = @ClassID 
        AND SectionID = @SectionID 
        AND AttendanceDate = @AttendanceDate;
        
      
        INSERT INTO Attendance (StudentID, ClassID, SectionID, 
                               AttendanceDate, Status, RecordedBy)
        SELECT 
            StudentID,
            @ClassID,
            @SectionID,
            @AttendanceDate,
            Status,
            @RecordedBy
        FROM OPENJSON(@AttendanceData)
        WITH (
            StudentID NVARCHAR(10) '$.StudentID',
            Status NVARCHAR(10) '$.Status'
        );
        
        COMMIT TRANSACTION;
        
        SET @ResultCode = 0;
        SET @ResultMessage = 'Attendance recorded for ' + 
            CAST(@@ROWCOUNT AS NVARCHAR(10)) + ' students';
        
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;
        
        SET @ResultCode = 1;
        SET @ResultMessage = 'Attendance error: ' + ERROR_MESSAGE();
    END CATCH
END;
GO



-- 2. TRIGGERS

CREATE TRIGGER trg_CalculateGrade
ON Grade
AFTER INSERT, UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    
    BEGIN TRY
        UPDATE g
        SET 
            Grade = CASE 
                WHEN i.Percentage >= 90 THEN 'A+'
                WHEN i.Percentage >= 80 THEN 'A'
                WHEN i.Percentage >= 70 THEN 'B'
                WHEN i.Percentage >= 60 THEN 'C'
                WHEN i.Percentage >= 50 THEN 'D'
                WHEN i.Percentage >= 40 THEN 'E'
                ELSE 'F'
            END,
            GradePoints = CASE 
                WHEN i.Percentage >= 90 THEN 4.0
                WHEN i.Percentage >= 80 THEN 3.7
                WHEN i.Percentage >= 70 THEN 3.3
                WHEN i.Percentage >= 60 THEN 3.0
                WHEN i.Percentage >= 50 THEN 2.7
                WHEN i.Percentage >= 40 THEN 2.3
                ELSE 0.0
            END,
            IsPassed = CASE 
                WHEN i.Percentage >= 40 THEN 1
                ELSE 0
            END
        FROM Grade g
        INNER JOIN inserted i ON g.GradeID = i.GradeID;
    END TRY
    BEGIN CATCH
        PRINT 'Error in grade calculation: ' + ERROR_MESSAGE();
    END CATCH
END;
GO


CREATE TRIGGER trg_UpdateFeeStatus
ON Fee
AFTER INSERT, UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    
    BEGIN TRY
        UPDATE f
        SET Status = CASE 
            WHEN i.PaidAmount = 0 THEN 'Pending'
            WHEN i.PaidAmount < i.Amount THEN 'Partial'
            WHEN i.PaidAmount = i.Amount THEN 'Paid'
            WHEN i.PaidAmount > i.Amount THEN 'Overpaid'
        END
        FROM Fee f
        INNER JOIN inserted i ON f.FeeID = i.FeeID;
    END TRY
    BEGIN CATCH
        PRINT 'Error in fee status update: ' + ERROR_MESSAGE();
    END CATCH
END;
GO


CREATE TRIGGER trg_AutoGenerateStudentID
ON Student
INSTEAD OF INSERT
AS
BEGIN
    SET NOCOUNT ON;
    
    DECLARE @NewStudentID NVARCHAR(10);
    DECLARE @LastID INT;
    

    SELECT @LastID = ISNULL(MAX(CAST(SUBSTRING(StudentID, 2, LEN(StudentID)) AS INT)), 0)
    FROM Student;
    
    SET @LastID = @LastID + 1;
    SET @NewStudentID = 'S' + RIGHT('000' + CAST(@LastID AS NVARCHAR(10)), 4);
    

    INSERT INTO Student (
        StudentID, FirstName, LastName, CNIC, DateOfBirth, Gender, BloodGroup,
        Nationality, Religion, Domicile, Address, City, Province, PostalCode,
        Phone, Email, DateOfAdmission, ClassID, SectionID, RollNumber, Status,
        PreviousSchool, AdmissionType, MedicalConditions, Allergies,
        EmergencyContactName, EmergencyContactPhone, CreatedDate
    )
    SELECT 
        @NewStudentID, FirstName, LastName, CNIC, DateOfBirth, Gender, BloodGroup,
        ISNULL(Nationality, 'Pakistani'), Religion, Domicile, Address, City, Province, PostalCode,
        Phone, Email, DateOfAdmission, ClassID, SectionID, RollNumber, 
        ISNULL(Status, 'Active'), PreviousSchool, 
        ISNULL(AdmissionType, 'Regular'), MedicalConditions, Allergies,
        EmergencyContactName, EmergencyContactPhone, GETDATE()
    FROM inserted;
END;
GO


CREATE TRIGGER trg_AutoGenerateTeacherID
ON Teacher
INSTEAD OF INSERT
AS
BEGIN
    SET NOCOUNT ON;
    
    DECLARE @NewTeacherID NVARCHAR(10);
    DECLARE @LastID INT;
    
    SELECT @LastID = ISNULL(MAX(CAST(SUBSTRING(TeacherID, 2, LEN(TeacherID)) AS INT)), 0)
    FROM Teacher;
    
    SET @LastID = @LastID + 1;
    SET @NewTeacherID = 'T' + RIGHT('000' + CAST(@LastID AS NVARCHAR(10)), 4);
    

    IF EXISTS (SELECT 1 FROM inserted WHERE Email NOT LIKE '%@school.edu.pk%' AND Email NOT LIKE '%@gmail.com%')
    BEGIN
        RAISERROR('Only school.edu.pk or gmail.com email domains are allowed for teachers', 16, 1);
        RETURN;
    END
    
    INSERT INTO Teacher (
        TeacherID, FirstName, LastName, CNIC, DateOfBirth, Gender, Qualification,
        Specialization, Designation, JoiningDate, ExperienceYears, Phone, AlternatePhone,
        Email, EmergencyContact, Address, City, Province, BloodGroup, BankAccountNumber,
        BankName, Salary, Status, CreatedDate
    )
    SELECT 
        @NewTeacherID, FirstName, LastName, CNIC, DateOfBirth, Gender, Qualification,
        Specialization, ISNULL(Designation, 'Teacher'), JoiningDate, ExperienceYears, 
        Phone, AlternatePhone, Email, EmergencyContact, Address, City, Province, 
        BloodGroup, BankAccountNumber, BankName, ISNULL(Salary, 0), 
        ISNULL(Status, 'Active'), GETDATE()
    FROM inserted;
END;
GO


CREATE TRIGGER trg_PreventDuplicateRollNumber
ON Student
AFTER INSERT, UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    
    IF EXISTS (
        SELECT 1
        FROM Student s
        INNER JOIN inserted i ON s.ClassID = i.ClassID 
            AND s.SectionID = i.SectionID 
            AND s.RollNumber = i.RollNumber
            AND s.StudentID != i.StudentID
            AND s.Status = 'Active'
    )
    BEGIN
        RAISERROR('Duplicate roll number in the same class and section is not allowed', 16, 1);
        ROLLBACK TRANSACTION;
    END
END;
GO


CREATE TRIGGER trg_UpdateStudentAgeCategory
ON Student
AFTER INSERT, UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    
    IF UPDATE(DateOfBirth)
    BEGIN
    
        UPDATE s
        SET s.Status = CASE 
            WHEN DATEDIFF(YEAR, s.DateOfBirth, GETDATE()) >= 18 AND s.Status = 'Active' 
            THEN 'Senior' 
            ELSE s.Status 
            END
        FROM Student s
        INNER JOIN inserted i ON s.StudentID = i.StudentID;
    END
END;
GO


CREATE TRIGGER trg_AutoGenerateAdmissionFee
ON Student
AFTER INSERT
AS
BEGIN
    SET NOCOUNT ON;
    
    INSERT INTO Fee (StudentID, ClassID, FeeType, Amount, DueDate, Status)
    SELECT 
        i.StudentID,
        i.ClassID,
        'Admission Fee',
        c.AnnualFee * 0.1, 
        DATEADD(DAY, 7, i.DateOfAdmission),
        'Pending'
    FROM inserted i
    INNER JOIN Class c ON i.ClassID = c.ClassID
    WHERE i.Status = 'Active';

    INSERT INTO Fee (StudentID, ClassID, FeeType, Amount, DueDate, Status)
    SELECT 
        i.StudentID,
        i.ClassID,
        'Monthly Tuition',
        c.MonthlyFee,
        DATEADD(DAY, 15, i.DateOfAdmission),
        'Pending'
    FROM inserted i
    INNER JOIN Class c ON i.ClassID = c.ClassID
    WHERE i.Status = 'Active';
END;
GO


CREATE TRIGGER trg_UpdateCapacityOnStatusChange
ON Student
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    
    IF UPDATE(Status) OR UPDATE(ClassID) OR UPDATE(SectionID)
    BEGIN
     
        UPDATE c
        SET c.CurrentEnrollment = (
            SELECT COUNT(*) 
            FROM Student s 
            WHERE s.ClassID = c.ClassID 
            AND s.Status = 'Active'
        )
        FROM Class c
        WHERE c.ClassID IN (
            SELECT ClassID FROM inserted
            UNION
            SELECT ClassID FROM deleted
        );
        
     
        UPDATE sec
        SET sec.CurrentStudents = (
            SELECT COUNT(*) 
            FROM Student s 
            WHERE s.SectionID = sec.SectionID 
            AND s.Status = 'Active'
        )
        FROM Section sec
        WHERE sec.SectionID IN (
            SELECT SectionID FROM inserted
            UNION
            SELECT SectionID FROM deleted
        );
    END
END;
GO


CREATE TRIGGER trg_ValidateTeacherWorkload
ON Teacher_Assignment
AFTER INSERT, UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    
    DECLARE @MaxWeeklyPeriods INT = 35; 
    

    IF EXISTS (
        SELECT ta.TeacherID
        FROM Teacher_Assignment ta
        INNER JOIN Class_Subject cs ON ta.ClassID = cs.ClassID AND ta.SubjectID = cs.SubjectID
        WHERE ta.Status = 'Active'
        AND ta.TeacherID IN (SELECT TeacherID FROM inserted)
        GROUP BY ta.TeacherID, ta.AcademicYear
        HAVING SUM(cs.WeeklyPeriods) > @MaxWeeklyPeriods
    )
    BEGIN
        RAISERROR('Teacher workload exceeds maximum weekly periods (35)', 16, 1);
        ROLLBACK TRANSACTION;
    END
END;
GO

CREATE TRIGGER trg_AutoGenerateExamSchedule
ON Exam
AFTER INSERT
AS
BEGIN
    SET NOCOUNT ON;
    

    INSERT INTO Grade (StudentID, SubjectID, ExamID, ClassID, SectionID, MarksObtained, TotalMarks, EnteredBy)
    SELECT 
        s.StudentID,
        cs.SubjectID,
        i.ExamID,
        s.ClassID,
        s.SectionID,
        0, 
        i.TotalMarks,
        i.ConductedBy
    FROM inserted i
    CROSS JOIN Student s
    INNER JOIN Class_Subject cs ON s.ClassID = cs.ClassID
    WHERE s.ClassID = i.ClassID
    AND s.Status = 'Active';
END;
GO


CREATE TRIGGER trg_MaintainFeeAuditLog
ON Fee
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    
    IF UPDATE(PaidAmount) OR UPDATE(Status) OR UPDATE(PaymentDate)
    BEGIN
     
        IF NOT EXISTS (SELECT 1 FROM sys.tables WHERE name = 'FeeAuditLog')
        BEGIN
            CREATE TABLE FeeAuditLog (
                AuditID INT IDENTITY(1,1) PRIMARY KEY,
                FeeID INT,
                StudentID NVARCHAR(10),
                OldPaidAmount DECIMAL(10,2),
                NewPaidAmount DECIMAL(10,2),
                OldStatus NVARCHAR(20),
                NewStatus NVARCHAR(20),
                PaymentDate DATE,
                ChangedBy NVARCHAR(50) DEFAULT SYSTEM_USER,
                ChangeDate DATETIME DEFAULT GETDATE()
            );
        END
        
    
        INSERT INTO FeeAuditLog (FeeID, StudentID, OldPaidAmount, NewPaidAmount, OldStatus, NewStatus, PaymentDate)
        SELECT 
            i.FeeID,
            i.StudentID,
            d.PaidAmount,
            i.PaidAmount,
            d.Status,
            i.Status,
            i.PaymentDate
        FROM inserted i
        INNER JOIN deleted d ON i.FeeID = d.FeeID
        WHERE i.PaidAmount != d.PaidAmount 
           OR i.Status != d.Status 
           OR i.PaymentDate != d.PaymentDate;
    END
END;
GO


CREATE TRIGGER trg_AutoPromoteStudents
ON AcademicYear
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    

    IF EXISTS (
        SELECT 1 
        FROM inserted i 
        INNER JOIN deleted d ON i.AcademicYearID = d.AcademicYearID
        WHERE d.Status != 'Completed' 
        AND i.Status = 'Completed'
    )
    BEGIN
        DECLARE @CompletedYear NVARCHAR(10);
        SELECT @CompletedYear = AcademicYearID FROM inserted WHERE Status = 'Completed';
        
        PRINT 'Academic year ' + @CompletedYear + ' completed. Run sp_PromoteStudents procedure.';
        
    END
END;
GO



-- =============================================
-- 6. VIEWS
-- =============================================

CREATE VIEW vw_StudentDetails AS
SELECT 
    s.StudentID, s.FullName, s.DateOfBirth, s.Gender, s.City, s.Province,
    s.Phone, s.Email, s.DateOfAdmission, s.Status,
    c.ClassName, c.Level, sec.SectionName,
    g.Name AS GuardianName, g.Relationship, g.Phone AS GuardianPhone
FROM Student s
LEFT JOIN Class c ON s.ClassID = c.ClassID
LEFT JOIN Section sec ON s.SectionID = sec.SectionID
LEFT JOIN Guardian g ON s.StudentID = g.StudentID AND g.IsPrimaryGuardian = 1;
GO

CREATE VIEW vw_TeacherAssignments AS
SELECT 
    ta.AssignmentID, ta.AcademicYear,
    t.TeacherID, t.FullName AS TeacherName, t.Specialization,
    s.SubjectName, c.ClassName, sec.SectionName,
    ta.IsClassTeacher, ta.AssignmentDate, ta.Status
FROM Teacher_Assignment ta
JOIN Teacher t ON ta.TeacherID = t.TeacherID
JOIN Subject s ON ta.SubjectID = s.SubjectID
JOIN Class c ON ta.ClassID = c.ClassID
JOIN Section sec ON ta.SectionID = sec.SectionID;
GO

-- =============================================
-- 7. INSERT SAMPLE DATA
-- =============================================

-- Insert Academic Years
INSERT INTO AcademicYear (AcademicYearID, YearName, StartDate, EndDate, Status)
VALUES 
('2024-25', 'Academic Year 2024-25', '2024-04-01', '2025-03-31', 'Active'),
('2023-24', 'Academic Year 2023-24', '2023-04-01', '2024-03-31', 'Completed');
GO

-- Insert Classes
INSERT INTO Class (ClassID, ClassName, Level, Description, MinAge, MaxAge, TotalSeats, MonthlyFee, AnnualFee)
VALUES 
('C001', 'Nursery', 'Nursery', 'Pre-primary education', 3, 4, 40, 3000.00, 30000.00),
('C002', 'KG-I', 'KG', 'Kindergarten I', 4, 5, 40, 3500.00, 35000.00),
('C003', 'Class 1', 'Primary', 'Elementary education Grade 1', 5, 6, 40, 4000.00, 40000.00);
GO

-- Insert Sections
INSERT INTO Section (SectionID, ClassID, SectionName, SectionCode, RoomNumber, MaxStudents)
VALUES 
('SEC001', 'C003', 'Section A', 'A', 'Room 101', 40),
('SEC002', 'C003', 'Section B', 'B', 'Room 102', 40);
GO

-- Insert Subjects
INSERT INTO Subject (SubjectID, SubjectCode, SubjectName, Description, SubjectType, Category, MinPassingMarks, TotalMarks)
VALUES 
('SUB001', 'ENG-101', 'English Language', 'Basic English grammar and comprehension', 'Compulsory', 'Languages', 33, 100),
('SUB002', 'URD-102', 'Urdu', 'National language of Pakistan', 'Compulsory', 'Languages', 33, 100),
('SUB003', 'MATH-103', 'Mathematics', 'Basic arithmetic and algebra', 'Compulsory', 'Science', 33, 100);
GO

-- Insert Teachers
INSERT INTO Teacher (TeacherID, FirstName, LastName, CNIC, DateOfBirth, Gender, Qualification, 
                    Specialization, Designation, JoiningDate, ExperienceYears, Phone, Email, Salary, Status)
VALUES 
('T001', 'Ahmed', 'Khan', '1234567890123', '1980-05-15', 'Male', 
 'M.Sc. Physics, B.Ed.', 'Physics', 'Senior Teacher', '2010-03-01', 14, 
 '0300-1234567', 'ahmed.khan@school.edu.pk', 80000.00, 'Active'),
('T002', 'Fatima', 'Ali', '2345678901234', '1985-08-22', 'Female', 
 'M.A. English, M.Ed.', 'English Literature', 'Teacher', '2015-06-15', 9, 
 '0312-2345678', 'fatima.ali@school.edu.pk', 60000.00, 'Active');
GO

-- Insert Users
INSERT INTO Users (Username, PasswordHash, Email, UserType, IsActive)
VALUES 
('admin', '8c6976e5b5410415bde908bd4dee15dfb167a9c873fc4bb8a81f6f2ab448a918', 'admin@school.edu.pk', 'Admin', 1),
('teacher', 'ef797c8118f02dfb649607dd5d3f8c7623048c9c063d532cc95c5ed7a898a64f', 'teacher@school.edu.pk', 'Teacher', 1);
GO

-- Insert System Settings
INSERT INTO SystemSettings (SettingKey, SettingValue, SettingType, Category, Description)
VALUES 
('school_name', 'Pakistani International School', 'Text', 'General', 'Name of the school'),
('school_address', 'Islamabad, Pakistan', 'Text', 'General', 'School address'),
('academic_year', '2024-25', 'Text', 'Academic', 'Current academic year');
GO

-- =============================================
-- 8. INSERT ADDITIONAL SAMPLE DATA (20 ROWS EACH)
-- =============================================

-- Insert additional Academic Years
INSERT INTO AcademicYear (AcademicYearID, YearName, StartDate, EndDate, Status)
VALUES 
('2025-26', 'Academic Year 2025-26', '2025-04-01', '2026-03-31', 'Upcoming'),
('2022-23', 'Academic Year 2022-23', '2022-04-01', '2023-03-31', 'Completed'),
('2021-22', 'Academic Year 2021-22', '2021-04-01', '2022-03-31', 'Completed'),
('2020-21', 'Academic Year 2020-21', '2020-04-01', '2021-03-31', 'Completed'),
('2019-20', 'Academic Year 2019-20', '2019-04-01', '2020-03-31', 'Completed'),
('2018-19', 'Academic Year 2018-19', '2018-04-01', '2019-03-31', 'Completed'),
('2017-18', 'Academic Year 2017-18', '2017-04-01', '2018-03-31', 'Completed'),
('2016-17', 'Academic Year 2016-17', '2016-04-01', '2017-03-31', 'Completed'),
('2015-16', 'Academic Year 2015-16', '2015-04-01', '2016-03-31', 'Completed'),
('2014-15', 'Academic Year 2014-15', '2014-04-01', '2015-03-31', 'Completed'),
('2013-14', 'Academic Year 2013-14', '2013-04-01', '2014-03-31', 'Completed'),
('2012-13', 'Academic Year 2012-13', '2012-04-01', '2013-03-31', 'Completed'),
('2011-12', 'Academic Year 2011-12', '2011-04-01', '2012-03-31', 'Completed'),
('2010-11', 'Academic Year 2010-11', '2010-04-01', '2011-03-31', 'Completed'),
('2009-10', 'Academic Year 2009-10', '2009-04-01', '2010-03-31', 'Completed'),
('2008-09', 'Academic Year 2008-09', '2008-04-01', '2009-03-31', 'Completed'),
('2007-08', 'Academic Year 2007-08', '2007-04-01', '2008-03-31', 'Completed'),
('2006-07', 'Academic Year 2006-07', '2006-04-01', '2007-03-31', 'Completed');
GO

-- Insert additional Classes
INSERT INTO Class (ClassID, ClassName, Level, Description, MinAge, MaxAge, TotalSeats, MonthlyFee, AnnualFee)
VALUES 
('C004', 'Class 2', 'Primary', 'Elementary education Grade 2', 6, 7, 40, 4500.00, 45000.00),
('C005', 'Class 3', 'Primary', 'Elementary education Grade 3', 7, 8, 40, 5000.00, 50000.00),
('C006', 'Class 4', 'Primary', 'Elementary education Grade 4', 8, 9, 40, 5500.00, 55000.00),
('C007', 'Class 5', 'Primary', 'Elementary education Grade 5', 9, 10, 40, 6000.00, 60000.00),
('C008', 'Class 6', 'Middle', 'Middle school Grade 6', 10, 11, 35, 7000.00, 70000.00),
('C009', 'Class 7', 'Middle', 'Middle school Grade 7', 11, 12, 35, 8000.00, 80000.00),
('C010', 'Class 8', 'Middle', 'Middle school Grade 8', 12, 13, 35, 9000.00, 90000.00),
('C011', 'Class 9', 'Matric', 'Matriculation Part-I', 13, 14, 30, 10000.00, 100000.00),
('C012', 'Class 10', 'Matric', 'Matriculation Part-II', 14, 15, 30, 11000.00, 110000.00),
('C013', 'Class 11', 'Intermediate', 'F.Sc/ICS Part-I', 15, 16, 25, 12000.00, 120000.00),
('C014', 'Class 12', 'Intermediate', 'F.Sc/ICS Part-II', 16, 17, 25, 13000.00, 130000.00),
('C015', 'KG-II', 'KG', 'Kindergarten II', 5, 6, 40, 3500.00, 35000.00),
('C016', 'Play Group', 'Pre-Nursery', 'Early childhood education', 2, 3, 30, 2500.00, 25000.00),
('C017', 'Montessori', 'Montessori', 'Montessori system', 3, 5, 30, 2800.00, 28000.00),
('C018', 'Hifz Class', 'Religious', 'Quran Memorization', 7, 15, 20, 4000.00, 40000.00),
('C019', 'Computer Class', 'Technical', 'Basic computer skills', 10, 18, 25, 3000.00, 30000.00),
('C020', 'Arts Class', 'Arts', 'Fine arts and crafts', 5, 16, 30, 2000.00, 20000.00);
GO

-- Insert additional Sections
INSERT INTO Section (SectionID, ClassID, SectionName, SectionCode, RoomNumber, MaxStudents)
VALUES 
('SEC003', 'C002', 'Section A', 'A', 'Room 103', 40),
('SEC004', 'C002', 'Section B', 'B', 'Room 104', 40),
('SEC005', 'C004', 'Section A', 'A', 'Room 201', 40),
('SEC006', 'C004', 'Section B', 'B', 'Room 202', 40),
('SEC007', 'C005', 'Section A', 'A', 'Room 203', 40),
('SEC008', 'C005', 'Section B', 'B', 'Room 204', 40),
('SEC009', 'C006', 'Section A', 'A', 'Room 205', 40),
('SEC010', 'C006', 'Section B', 'B', 'Room 206', 40),
('SEC011', 'C007', 'Section A', 'A', 'Room 207', 40),
('SEC012', 'C007', 'Section B', 'B', 'Room 208', 40),
('SEC013', 'C008', 'Blue', 'BL', 'Room 301', 35),
('SEC014', 'C008', 'Green', 'GR', 'Room 302', 35),
('SEC015', 'C009', 'Red', 'RD', 'Room 303', 35),
('SEC016', 'C009', 'Yellow', 'YL', 'Room 304', 35),
('SEC017', 'C010', 'Science', 'SC', 'Room 305', 35),
('SEC018', 'C010', 'Arts', 'AR', 'Room 306', 35),
('SEC019', 'C011', 'Pre-Medical', 'PM', 'Lab 101', 30),
('SEC020', 'C011', 'Pre-Engineering', 'PE', 'Lab 102', 30);
GO

-- Insert Students
INSERT INTO Student (StudentID, FirstName, LastName, CNIC, DateOfBirth, Gender, BloodGroup, 
                    Address, City, Province, Phone, Email, DateOfAdmission, 
                    ClassID, SectionID, RollNumber, Status, PreviousSchool)
VALUES 
('S001', 'Ali', 'Ahmed', '1111111111111', '2015-03-15', 'Male', 'O+', 'House 1, Street 2', 'Islamabad', 'Islamabad', '051-1111111', 'ali.ahmed@email.com', '2024-04-01', 'C003', 'SEC001', 1, 'Active', 'Little Angels School'),
('S002', 'Sara', 'Khan', '1111111111112', '2015-05-20', 'Female', 'A+', 'House 2, Street 3', 'Rawalpindi', 'Punjab', '051-1111112', 'sara.khan@email.com', '2024-04-01', 'C003', 'SEC001', 2, 'Active', 'The City School'),
('S003', 'Mohammad', 'Hassan', '1111111111113', '2015-07-10', 'Male', 'B+', 'House 3, Street 4', 'Islamabad', 'Islamabad', '051-1111113', 'm.hassan@email.com', '2024-04-01', 'C003', 'SEC001', 3, 'Active', 'Roots School'),
('S004', 'Fatima', 'Raza', '1111111111114', '2014-09-25', 'Female', 'AB+', 'House 4, Street 5', 'Lahore', 'Punjab', '042-1111114', 'fatima.raza@email.com', '2024-04-01', 'C004', 'SEC005', 1, 'Active', 'Beaconhouse School'),
('S005', 'Usman', 'Malik', '1111111111115', '2014-11-30', 'Male', 'O-', 'House 5, Street 6', 'Karachi', 'Sindh', '021-1111115', 'usman.malik@email.com', '2024-04-01', 'C004', 'SEC005', 2, 'Active', 'Karachi Grammar'),
('S006', 'Ayesha', 'Yousuf', '1111111111116', '2014-01-15', 'Female', 'A-', 'House 6, Street 7', 'Peshawar', 'KPK', '091-1111116', 'ayesha.y@email.com', '2024-04-01', 'C004', 'SEC005', 3, 'Active', 'Peshawar Public'),
('S007', 'Bilal', 'Iqbal', '1111111111117', '2013-02-20', 'Male', 'B-', 'House 7, Street 8', 'Quetta', 'Balochistan', '081-1111117', 'bilal.iqbal@email.com', '2024-04-01', 'C005', 'SEC007', 1, 'Active', 'Quetta Model'),
('S008', 'Zainab', 'Shah', '1111111111118', '2013-04-10', 'Female', 'O+', 'House 8, Street 9', 'Faisalabad', 'Punjab', '041-1111118', 'zainab.shah@email.com', '2024-04-01', 'C005', 'SEC007', 2, 'Active', 'Divisional Public'),
('S009', 'Hamza', 'Qureshi', '1111111111119', '2012-06-05', 'Male', 'A+', 'House 9, Street 10', 'Multan', 'Punjab', '061-1111119', 'hamza.q@email.com', '2024-04-01', 'C006', 'SEC009', 1, 'Active', 'Nishat School'),
('S010', 'Maryam', 'Abbas', '1111111111120', '2012-08-15', 'Female', 'B+', 'House 10, Street 11', 'Gujranwala', 'Punjab', '055-1111120', 'maryam.abbas@email.com', '2024-04-01', 'C006', 'SEC009', 2, 'Active', 'Crescent School'),
('S011', 'Omar', 'Farooq', '1111111111121', '2011-10-20', 'Male', 'AB-', 'House 11, Street 12', 'Sialkot', 'Punjab', '052-1111121', 'omar.f@email.com', '2024-04-01', 'C007', 'SEC011', 1, 'Active', 'Sialkot Public'),
('S012', 'Hina', 'Noor', '1111111111122', '2011-12-25', 'Female', 'O+', 'House 12, Street 13', 'Sargodha', 'Punjab', '048-1111122', 'hina.noor@email.com', '2024-04-01', 'C007', 'SEC011', 2, 'Active', 'Sargodha Model'),
('S013', 'Kashif', 'Ali', '1111111111123', '2010-03-01', 'Male', 'A-', 'House 13, Street 14', 'Bahawalpur', 'Punjab', '062-1111123', 'kashif.ali@email.com', '2024-04-01', 'C008', 'SEC013', 1, 'Active', 'Sadiq Public'),
('S014', 'Nida', 'Rashid', '1111111111124', '2010-05-10', 'Female', 'B-', 'House 14, Street 15', 'Hyderabad', 'Sindh', '022-1111124', 'nida.r@email.com', '2024-04-01', 'C008', 'SEC013', 2, 'Active', 'St. Marys'),
('S015', 'Rashid', 'Mehmood', '1111111111125', '2009-07-15', 'Male', 'O+', 'House 15, Street 16', 'Sukkur', 'Sindh', '071-1111125', 'rashid.m@email.com', '2024-04-01', 'C009', 'SEC015', 1, 'Active', 'Sukkur Public'),
('S016', 'Sadia', 'Akhtar', '1111111111126', '2009-09-20', 'Female', 'A+', 'House 16, Street 17', 'Mardan', 'KPK', '093-1111126', 'sadia.a@email.com', '2024-04-01', 'C009', 'SEC015', 2, 'Active', 'Mardan Model'),
('S017', 'Tariq', 'Naveed', '1111111111127', '2008-11-05', 'Male', 'B+', 'House 17, Street 18', 'Abbottabad', 'KPK', '099-1111127', 'tariq.n@email.com', '2024-04-01', 'C010', 'SEC017', 1, 'Active', 'Army Public'),
('S018', 'Fariha', 'Jamal', '1111111111128', '2008-01-10', 'Female', 'AB+', 'House 18, Street 19', 'Mirpur', 'AJK', '058-1111128', 'fariha.j@email.com', '2024-04-01', 'C010', 'SEC017', 2, 'Active', 'Kashmir Model'),
('S019', 'Waqas', 'Arif', '1111111111129', '2007-02-15', 'Male', 'O-', 'House 19, Street 20', 'Gwadar', 'Balochistan', '086-1111129', 'waqas.arif@email.com', '2024-04-01', 'C011', 'SEC019', 1, 'Active', 'Gwadar Public'),
('S020', 'Rabia', 'Saeed', '1111111111130', '2007-04-20', 'Female', 'A-', 'House 20, Street 21', 'Dera Ismail', 'KPK', '096-1111130', 'rabia.saeed@email.com', '2024-04-01', 'C011', 'SEC019', 2, 'Active', 'DI Khan Public');
GO



