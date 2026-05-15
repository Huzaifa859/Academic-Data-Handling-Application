# grade_dialog.py
from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QComboBox, QDateEdit, QTextEdit,
                             QPushButton, QMessageBox, QFormLayout, 
                             QGroupBox, QTabWidget, QWidget, QSpinBox,
                             QDoubleSpinBox, QCheckBox, QGridLayout,
                             QTableWidget, QTableWidgetItem, QHeaderView,
                             QAbstractItemView)
from PyQt5.QtCore import Qt, QDate
from PyQt5.QtGui import QFont, QColor
from datetime import datetime

class GradeDialog(QDialog):
    """Dialog for managing grades"""
    def __init__(self, db_handler, grade_data=None, parent=None):
        super().__init__(parent)
        self.db_handler = db_handler
        self.grade_data = grade_data
        self.is_edit_mode = grade_data is not None
        self.selected_student_id = None
        self.selected_exam_id = None
        self.init_ui()
        self.load_students()
        self.load_exams()
        self.load_subjects()
    
    def init_ui(self):
        title = "Edit Grade" if self.is_edit_mode else "Add New Grade"
        self.setWindowTitle(title)
        self.setGeometry(300, 200, 800, 600)
        
        font = QFont("Segoe UI", 10)
        self.setFont(font)
        
        layout = QVBoxLayout(self)
        
        # Create tabs
        tabs = QTabWidget()
        
        # Single Grade Entry Tab
        single_tab = self.create_single_grade_tab()
        tabs.addTab(single_tab, "Single Entry")
        
        # Bulk Entry Tab
        bulk_tab = self.create_bulk_grade_tab()
        tabs.addTab(bulk_tab, "Bulk Entry")
        
        layout.addWidget(tabs)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        save_text = "Update" if self.is_edit_mode else "Save"
        self.save_btn = QPushButton(save_text)
        self.save_btn.clicked.connect(self.save_grade)
        self.save_btn.setStyleSheet("""
            QPushButton {
                padding: 10px 20px;
                background-color: #10b981;
                color: white;
                font-weight: bold;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #0da271;
            }
        """)
        
        cancel_btn = QPushButton("Cancel")
        cancel_btn.clicked.connect(self.reject)
        cancel_btn.setStyleSheet("""
            QPushButton {
                padding: 10px 20px;
                background-color: #6b7280;
                color: white;
                font-weight: bold;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #4b5563;
            }
        """)
        
        button_layout.addStretch()
        button_layout.addWidget(self.save_btn)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)
        
        # Load data if editing
        if self.is_edit_mode:
            self.load_existing_data()
    
    def create_single_grade_tab(self):
        """Create tab for single grade entry"""
        widget = QWidget()
        layout = QFormLayout(widget)
        layout.setSpacing(10)
        
        # Student selection
        self.student_combo = QComboBox()
        layout.addRow("Student:", self.student_combo)
        
        # Exam selection
        self.exam_combo = QComboBox()
        self.exam_combo.currentIndexChanged.connect(self.on_exam_selected)
        layout.addRow("Exam:", self.exam_combo)
        
        # Subject selection
        self.subject_combo = QComboBox()
        layout.addRow("Subject:", self.subject_combo)
        
        # Class and Section (auto-filled)
        self.class_label = QLabel("")
        layout.addRow("Class:", self.class_label)
        
        self.section_label = QLabel("")
        layout.addRow("Section:", self.section_label)
        
        # Marks
        marks_group = QHBoxLayout()
        self.marks_obtained = QSpinBox()
        self.marks_obtained.setRange(0, 500)
        self.marks_obtained.setValue(75)
        self.total_marks = QSpinBox()
        self.total_marks.setRange(0, 500)
        self.total_marks.setValue(100)
        self.total_marks.valueChanged.connect(self.calculate_percentage)
        self.marks_obtained.valueChanged.connect(self.calculate_percentage)
        
        marks_group.addWidget(QLabel("Obtained:"))
        marks_group.addWidget(self.marks_obtained)
        marks_group.addWidget(QLabel("Total:"))
        marks_group.addWidget(self.total_marks)
        layout.addRow("Marks:", marks_group)
        
        # Results
        self.percentage_label = QLabel("Percentage: 75%")
        self.grade_label = QLabel("Grade: B")
        self.pass_fail_label = QLabel("Status: Pass")
        
        layout.addRow(self.percentage_label)
        layout.addRow(self.grade_label)
        layout.addRow(self.pass_fail_label)
        
        # Remarks
        self.remarks = QTextEdit()
        self.remarks.setMaximumHeight(60)
        self.remarks.setPlaceholderText("Any remarks about the grade...")
        layout.addRow("Remarks:", self.remarks)
        
        return widget
    
    def create_bulk_grade_tab(self):
        """Create tab for bulk grade entry"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Exam selection for bulk
        bulk_group = QGroupBox("Bulk Grade Entry")
        bulk_layout = QFormLayout(bulk_group)
        
        self.bulk_exam_combo = QComboBox()
        self.bulk_exam_combo.currentIndexChanged.connect(self.load_students_for_bulk)
        bulk_layout.addRow("Exam:", self.bulk_exam_combo)
        
        self.bulk_subject_combo = QComboBox()
        bulk_layout.addRow("Subject:", self.bulk_subject_combo)
        
        load_btn = QPushButton("Load Students")
        load_btn.clicked.connect(self.populate_bulk_table)
        load_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 16px;
                background-color: #3b82f6;
                color: white;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #2563eb;
            }
        """)
        bulk_layout.addRow(load_btn)
        
        layout.addWidget(bulk_group)
        
        # Bulk table
        self.bulk_table = QTableWidget()
        self.bulk_table.setColumnCount(4)
        self.bulk_table.setHorizontalHeaderLabels(["Student ID", "Name", "Marks Obtained", "Remarks"])
        self.bulk_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
        layout.addWidget(self.bulk_table)
        
        return widget
    
    def load_students(self):
        """Load students from database"""
        try:
            self.db_handler.cursor.execute("""
                SELECT StudentID, FirstName + ' ' + LastName as FullName 
                FROM Student 
                WHERE Status = 'Active'
                ORDER BY FullName
            """)
            students = self.db_handler.cursor.fetchall()
            
            self.student_combo.clear()
            self.student_combo.addItem("-- Select Student --", None)
            for student in students:
                self.student_combo.addItem(f"{student[1]} ({student[0]})", student[0])
                
        except Exception as e:
            print(f"Error loading students: {e}")
    
    def load_exams(self):
        """Load exams from database"""
        try:
            self.db_handler.cursor.execute("""
                SELECT ExamID, ExamName, ClassID 
                FROM Exam 
                WHERE Status = 'Scheduled' OR Status = 'Conducted'
                ORDER BY ExamDate DESC
            """)
            exams = self.db_handler.cursor.fetchall()
            
            self.exam_combo.clear()
            self.exam_combo.addItem("-- Select Exam --", None)
            
            self.bulk_exam_combo.clear()
            self.bulk_exam_combo.addItem("-- Select Exam --", None)
            
            for exam in exams:
                display_text = f"{exam[1]} ({exam[0]})"
                self.exam_combo.addItem(display_text, exam[0])
                self.bulk_exam_combo.addItem(display_text, exam[0])
                
        except Exception as e:
            print(f"Error loading exams: {e}")
    
    def load_subjects(self):
        """Load subjects from database"""
        try:
            self.db_handler.cursor.execute("SELECT SubjectID, SubjectName FROM Subject ORDER BY SubjectName")
            subjects = self.db_handler.cursor.fetchall()
            
            self.subject_combo.clear()
            self.subject_combo.addItem("-- Select Subject --", None)
            
            self.bulk_subject_combo.clear()
            self.bulk_subject_combo.addItem("-- Select Subject --", None)
            
            for subject in subjects:
                self.subject_combo.addItem(f"{subject[1]} ({subject[0]})", subject[0])
                self.bulk_subject_combo.addItem(f"{subject[1]} ({subject[0]})", subject[0])
                
        except Exception as e:
            print(f"Error loading subjects: {e}")
    
    def on_exam_selected(self):
        """When exam is selected, get its total marks"""
        exam_id = self.exam_combo.currentData()
        if exam_id:
            try:
                self.db_handler.cursor.execute("SELECT TotalMarks FROM Exam WHERE ExamID = ?", exam_id)
                result = self.db_handler.cursor.fetchone()
                if result and result[0]:
                    self.total_marks.setValue(int(result[0]))
            except:
                pass
    
    def calculate_percentage(self):
        """Calculate and display percentage, grade, and pass/fail"""
        obtained = self.marks_obtained.value()
        total = self.total_marks.value()
        
        if total > 0:
            percentage = (obtained / total) * 100
            
            # Determine grade
            if percentage >= 90:
                grade = "A+"
                status = "Pass"
                status_color = "#10b981"
            elif percentage >= 80:
                grade = "A"
                status = "Pass"
                status_color = "#10b981"
            elif percentage >= 70:
                grade = "B"
                status = "Pass"
                status_color = "#10b981"
            elif percentage >= 60:
                grade = "C"
                status = "Pass"
                status_color = "#10b981"
            elif percentage >= 50:
                grade = "D"
                status = "Pass"
                status_color = "#10b981"
            elif percentage >= 40:
                grade = "E"
                status = "Pass"
                status_color = "#10b981"
            else:
                grade = "F"
                status = "Fail"
                status_color = "#ef4444"
            
            self.percentage_label.setText(f"Percentage: {percentage:.1f}%")
            self.grade_label.setText(f"Grade: {grade}")
            self.pass_fail_label.setText(f"Status: {status}")
            self.pass_fail_label.setStyleSheet(f"color: {status_color}; font-weight: bold;")
    
    def load_students_for_bulk(self):
        """Load students for bulk entry based on selected exam"""
        exam_id = self.bulk_exam_combo.currentData()
        if exam_id:
            try:
                self.db_handler.cursor.execute("""
                    SELECT ClassID FROM Exam WHERE ExamID = ?
                """, (exam_id,))
                result = self.db_handler.cursor.fetchone()
                if result:
                    class_id = result[0]
                    
                    self.db_handler.cursor.execute("""
                        SELECT s.StudentID, s.FirstName + ' ' + s.LastName as FullName
                        FROM Student s
                        WHERE s.ClassID = ? AND s.Status = 'Active'
                        ORDER BY s.RollNumber
                    """, (class_id,))
                    students = self.db_handler.cursor.fetchall()
                    
                    # Store for later use
                    self.bulk_students = students
                    
            except Exception as e:
                print(f"Error loading students for bulk: {e}")
    
    def populate_bulk_table(self):
        """Populate bulk table with students"""
        exam_id = self.bulk_exam_combo.currentData()
        subject_id = self.bulk_subject_combo.currentData()
        
        if not exam_id or not subject_id:
            QMessageBox.warning(self, "Warning", "Please select both exam and subject!")
            return
        
        try:
            # Get exam details
            self.db_handler.cursor.execute("SELECT TotalMarks FROM Exam WHERE ExamID = ?", (exam_id,))
            exam_result = self.db_handler.cursor.fetchone()
            total_marks = exam_result[0] if exam_result else 100
            
            # Get students for the exam's class
            self.db_handler.cursor.execute("""
                SELECT ClassID FROM Exam WHERE ExamID = ?
            """, (exam_id,))
            class_result = self.db_handler.cursor.fetchone()
            
            if not class_result:
                QMessageBox.warning(self, "Warning", "Could not find class for selected exam!")
                return
            
            class_id = class_result[0]
            
            self.db_handler.cursor.execute("""
                SELECT s.StudentID, s.FirstName + ' ' + s.LastName as FullName
                FROM Student s
                WHERE s.ClassID = ? AND s.Status = 'Active'
                ORDER BY s.RollNumber
            """, (class_id,))
            students = self.db_handler.cursor.fetchall()
            
            self.bulk_table.setRowCount(len(students))
            
            for i, student in enumerate(students):
                # Student ID
                item = QTableWidgetItem(student[0])
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                self.bulk_table.setItem(i, 0, item)
                
                # Student Name
                item = QTableWidgetItem(student[1])
                item.setFlags(item.flags() & ~Qt.ItemIsEditable)
                self.bulk_table.setItem(i, 1, item)
                
                # Marks Obtained (editable)
                marks_item = QTableWidgetItem("0")
                self.bulk_table.setItem(i, 2, marks_item)
                
                # Remarks (editable)
                remarks_item = QTableWidgetItem("")
                self.bulk_table.setItem(i, 3, remarks_item)
            
            self.total_marks_for_bulk = total_marks
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to populate table: {str(e)}")
    
    def load_existing_data(self):
        """Load existing grade data"""
        if not self.grade_data:
            return
        
        try:
            # Find and select student
            student_id = self.grade_data[1]
            for i in range(self.student_combo.count()):
                if self.student_combo.itemData(i) == student_id:
                    self.student_combo.setCurrentIndex(i)
                    break
            
            # Find and select exam
            exam_id = self.grade_data[3]
            for i in range(self.exam_combo.count()):
                if self.exam_combo.itemData(i) == exam_id:
                    self.exam_combo.setCurrentIndex(i)
                    break
            
            # Find and select subject
            subject_id = self.grade_data[2]
            for i in range(self.subject_combo.count()):
                if self.subject_combo.itemData(i) == subject_id:
                    self.subject_combo.setCurrentIndex(i)
                    break
            
            # Set marks
            self.marks_obtained.setValue(self.grade_data[6] if self.grade_data[6] else 0)
            self.total_marks.setValue(self.grade_data[7] if self.grade_data[7] else 100)
            
            # Calculate and display results
            self.calculate_percentage()
            
            # Set remarks
            self.remarks.setText(self.grade_data[10] if self.grade_data[10] else "")
            
        except Exception as e:
            print(f"Error loading grade data: {e}")
    
    def save_grade(self):
        """Save grade data - either single or bulk"""
        current_tab = self.parent().currentWidget() if hasattr(self.parent(), 'currentWidget') else None
        
        if current_tab and current_tab.objectName() == "Bulk Entry":
            self.save_bulk_grades()
        else:
            self.save_single_grade()
    
    def save_single_grade(self):
        """Save single grade entry"""
        # Validate required fields
        student_id = self.student_combo.currentData()
        if not student_id:
            QMessageBox.warning(self, "Validation Error", "Please select a student!")
            return
        
        exam_id = self.exam_combo.currentData()
        if not exam_id:
            QMessageBox.warning(self, "Validation Error", "Please select an exam!")
            return
        
        subject_id = self.subject_combo.currentData()
        if not subject_id:
            QMessageBox.warning(self, "Validation Error", "Please select a subject!")
            return
        
        # Get class and section from student
        try:
            self.db_handler.cursor.execute("""
                SELECT ClassID, SectionID FROM Student WHERE StudentID = ?
            """, (student_id,))
            student_info = self.db_handler.cursor.fetchone()
            
            if not student_info:
                QMessageBox.warning(self, "Error", "Student information not found!")
                return
            
            class_id = student_info[0]
            section_id = student_info[1]
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to get student info: {str(e)}")
            return
        
        # Calculate grade and status
        obtained = self.marks_obtained.value()
        total = self.total_marks.value()
        percentage = (obtained / total * 100) if total > 0 else 0
        
        # Determine grade based on percentage
        if percentage >= 90:
            grade = "A+"
            grade_points = 4.0
            is_passed = 1
        elif percentage >= 80:
            grade = "A"
            grade_points = 3.7
            is_passed = 1
        elif percentage >= 70:
            grade = "B"
            grade_points = 3.3
            is_passed = 1
        elif percentage >= 60:
            grade = "C"
            grade_points = 3.0
            is_passed = 1
        elif percentage >= 50:
            grade = "D"
            grade_points = 2.7
            is_passed = 1
        elif percentage >= 40:
            grade = "E"
            grade_points = 2.3
            is_passed = 1
        else:
            grade = "F"
            grade_points = 0.0
            is_passed = 0
        
        try:
            # Check if grade already exists
            self.db_handler.cursor.execute("""
                SELECT GradeID FROM Grade 
                WHERE StudentID = ? AND ExamID = ? AND SubjectID = ?
            """, (student_id, exam_id, subject_id))
            
            existing = self.db_handler.cursor.fetchone()
            
            if existing:
                # Update existing grade
                query = """
                    UPDATE Grade SET
                        MarksObtained = ?, TotalMarks = ?,
                        Grade = ?, GradePoints = ?, IsPassed = ?,
                        Remarks = ?, EnteredBy = ?, EnteredDate = GETDATE()
                    WHERE StudentID = ? AND ExamID = ? AND SubjectID = ?
                """
                
                params = (
                    obtained, total,
                    grade, grade_points, is_passed,
                    self.remarks.toPlainText(),
                    'Teacher',
                    student_id, exam_id, subject_id
                )
            else:
                # Insert new grade
                query = """
                    INSERT INTO Grade (
                        StudentID, SubjectID, ExamID, ClassID, SectionID,
                        MarksObtained, TotalMarks, Grade, GradePoints,
                        Remarks, IsPassed, EnteredBy
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """
                
                params = (
                    student_id, subject_id, exam_id, class_id, section_id,
                    obtained, total, grade, grade_points,
                    self.remarks.toPlainText(), is_passed, 'Teacher'
                )
            
            self.db_handler.cursor.execute(query, params)
            self.db_handler.connection.commit()
            
            QMessageBox.information(self, "Success", "Grade saved successfully!")
            self.accept()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save grade: {str(e)}")
    
    def save_bulk_grades(self):
        """Save bulk grades"""
        exam_id = self.bulk_exam_combo.currentData()
        subject_id = self.bulk_subject_combo.currentData()
        
        if not exam_id or not subject_id:
            QMessageBox.warning(self, "Validation Error", "Please select both exam and subject!")
            return
        
        if self.bulk_table.rowCount() == 0:
            QMessageBox.warning(self, "Validation Error", "No students loaded for bulk entry!")
            return
        
        try:
            # Begin transaction
            self.db_handler.begin_transaction()
            
            success_count = 0
            error_count = 0
            
            for row in range(self.bulk_table.rowCount()):
                try:
                    student_id_item = self.bulk_table.item(row, 0)
                    marks_item = self.bulk_table.item(row, 2)
                    remarks_item = self.bulk_table.item(row, 3)
                    
                    if not student_id_item or not marks_item:
                        continue
                    
                    student_id = student_id_item.text()
                    marks_obtained = int(marks_item.text()) if marks_item.text().isdigit() else 0
                    remarks = remarks_item.text() if remarks_item else ""
                    
                    # Get student class and section
                    self.db_handler.cursor.execute("""
                        SELECT ClassID, SectionID FROM Student WHERE StudentID = ?
                    """, (student_id,))
                    student_info = self.db_handler.cursor.fetchone()
                    
                    if not student_info:
                        error_count += 1
                        continue
                    
                    class_id, section_id = student_info
                    
                    # Calculate percentage and grade
                    total_marks = self.total_marks_for_bulk
                    percentage = (marks_obtained / total_marks * 100) if total_marks > 0 else 0
                    
                    # Determine grade
                    if percentage >= 90:
                        grade = "A+"
                        grade_points = 4.0
                        is_passed = 1
                    elif percentage >= 80:
                        grade = "A"
                        grade_points = 3.7
                        is_passed = 1
                    elif percentage >= 70:
                        grade = "B"
                        grade_points = 3.3
                        is_passed = 1
                    elif percentage >= 60:
                        grade = "C"
                        grade_points = 3.0
                        is_passed = 1
                    elif percentage >= 50:
                        grade = "D"
                        grade_points = 2.7
                        is_passed = 1
                    elif percentage >= 40:
                        grade = "E"
                        grade_points = 2.3
                        is_passed = 1
                    else:
                        grade = "F"
                        grade_points = 0.0
                        is_passed = 0
                    
                    # Check if grade exists
                    self.db_handler.cursor.execute("""
                        SELECT GradeID FROM Grade 
                        WHERE StudentID = ? AND ExamID = ? AND SubjectID = ?
                    """, (student_id, exam_id, subject_id))
                    
                    existing = self.db_handler.cursor.fetchone()
                    
                    if existing:
                        # Update
                        update_query = """
                            UPDATE Grade SET
                                MarksObtained = ?, TotalMarks = ?,
                                Grade = ?, GradePoints = ?, IsPassed = ?,
                                Remarks = ?, EnteredBy = ?, EnteredDate = GETDATE()
                            WHERE StudentID = ? AND ExamID = ? AND SubjectID = ?
                        """
                        
                        update_params = (
                            marks_obtained, total_marks,
                            grade, grade_points, is_passed,
                            remarks, 'Teacher',
                            student_id, exam_id, subject_id
                        )
                        
                        self.db_handler.cursor.execute(update_query, update_params)
                    else:
                        # Insert
                        insert_query = """
                            INSERT INTO Grade (
                                StudentID, SubjectID, ExamID, ClassID, SectionID,
                                MarksObtained, TotalMarks, Grade, GradePoints,
                                Remarks, IsPassed, EnteredBy
                            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """
                        
                        insert_params = (
                            student_id, subject_id, exam_id, class_id, section_id,
                            marks_obtained, total_marks, grade, grade_points,
                            remarks, is_passed, 'Teacher'
                        )
                        
                        self.db_handler.cursor.execute(insert_query, insert_params)
                    
                    success_count += 1
                    
                except Exception as e:
                    print(f"Error saving grade for row {row}: {e}")
                    error_count += 1
            
            # Commit transaction
            self.db_handler.commit_transaction()
            
            if error_count == 0:
                QMessageBox.information(self, "Success", 
                    f"Successfully saved grades for {success_count} students!")
                self.accept()
            else:
                QMessageBox.warning(self, "Partial Success", 
                    f"Saved grades for {success_count} students. "
                    f"Failed to save {error_count} grades.")
                self.accept()
            
        except Exception as e:
            self.db_handler.rollback_transaction()
            QMessageBox.critical(self, "Error", f"Failed to save bulk grades: {str(e)}")