# student_dialog.py
from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QComboBox, QDateEdit, QTextEdit,
                             QPushButton, QMessageBox, QFormLayout, 
                             QGroupBox, QTabWidget, QWidget, QSpinBox,
                             QDoubleSpinBox, QCheckBox, QGridLayout)
from PyQt5.QtCore import Qt, QDate
from PyQt5.QtGui import QFont
from datetime import datetime

class StudentDialog(QDialog):
    """Dialog for adding/editing students"""
    def __init__(self, db_handler, student_data=None, parent=None):
        super().__init__(parent)
        self.db_handler = db_handler
        self.student_data = student_data
        self.is_edit_mode = student_data is not None
        self.init_ui()
        self.load_class_data()
    
    def init_ui(self):
        title = "Edit Student" if self.is_edit_mode else "Add New Student"
        self.setWindowTitle(title)
        self.setGeometry(300, 200, 700, 600)
        
        font = QFont("Segoe UI", 10)
        self.setFont(font)
        
        layout = QVBoxLayout(self)
        
        # Create tab widget
        tabs = QTabWidget()
        
        # Basic Info Tab
        basic_tab = self.create_basic_info_tab()
        tabs.addTab(basic_tab, "Basic Information")
        
        # Academic Info Tab
        academic_tab = self.create_academic_info_tab()
        tabs.addTab(academic_tab, "Academic Information")
        
        # Guardian Info Tab
        guardian_tab = self.create_guardian_info_tab()
        tabs.addTab(guardian_tab, "Guardian Information")
        
        layout.addWidget(tabs)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        save_text = "Update" if self.is_edit_mode else "Save"
        self.save_btn = QPushButton(save_text)
        self.save_btn.clicked.connect(self.save_student)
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
    
    def create_basic_info_tab(self):
        widget = QWidget()
        layout = QFormLayout(widget)
        layout.setSpacing(10)
        
        # Student ID
        self.student_id = QLineEdit()
        self.student_id.setPlaceholderText("Auto-generated if new")
        layout.addRow("Student ID:", self.student_id)
        
        # Name
        name_layout = QHBoxLayout()
        self.first_name = QLineEdit()
        self.first_name.setPlaceholderText("First Name")
        self.last_name = QLineEdit()
        self.last_name.setPlaceholderText("Last Name")
        name_layout.addWidget(self.first_name)
        name_layout.addWidget(self.last_name)
        layout.addRow("Name:", name_layout)
        
        # Date of Birth
        self.dob = QDateEdit()
        self.dob.setDate(QDate.currentDate().addYears(-10))
        self.dob.setCalendarPopup(True)
        layout.addRow("Date of Birth:", self.dob)
        
        # Gender
        self.gender = QComboBox()
        self.gender.addItems(["Male", "Female"])
        layout.addRow("Gender:", self.gender)
        
        # Contact Info
        contact_group = QGroupBox("Contact Information")
        contact_layout = QFormLayout(contact_group)
        
        self.phone = QLineEdit()
        self.phone.setPlaceholderText("0300-1234567")
        contact_layout.addRow("Phone:", self.phone)
        
        self.email = QLineEdit()
        self.email.setPlaceholderText("student@example.com")
        contact_layout.addRow("Email:", self.email)
        
        self.address = QTextEdit()
        self.address.setMaximumHeight(60)
        contact_layout.addRow("Address:", self.address)
        
        layout.addRow(contact_group)
        
        # Medical Info
        medical_group = QGroupBox("Medical Information")
        medical_layout = QFormLayout(medical_group)
        
        self.blood_group = QComboBox()
        self.blood_group.addItems(["", "O+", "O-", "A+", "A-", "B+", "B-", "AB+", "AB-"])
        medical_layout.addRow("Blood Group:", self.blood_group)
        
        self.medical_conditions = QTextEdit()
        self.medical_conditions.setMaximumHeight(40)
        self.medical_conditions.setPlaceholderText("Any medical conditions...")
        medical_layout.addRow("Medical Conditions:", self.medical_conditions)
        
        self.allergies = QTextEdit()
        self.allergies.setMaximumHeight(40)
        self.allergies.setPlaceholderText("Any allergies...")
        medical_layout.addRow("Allergies:", self.allergies)
        
        layout.addRow(medical_group)
        
        return widget
    
    def create_academic_info_tab(self):
        widget = QWidget()
        layout = QFormLayout(widget)
        layout.setSpacing(10)
        
        # Admission Info
        admission_group = QGroupBox("Admission Information")
        admission_layout = QFormLayout(admission_group)
        
        self.admission_date = QDateEdit()
        self.admission_date.setDate(QDate.currentDate())
        self.admission_date.setCalendarPopup(True)
        admission_layout.addRow("Admission Date:", self.admission_date)
        
        self.admission_type = QComboBox()
        self.admission_type.addItems(["Regular", "Transfer", "Scholarship"])
        admission_layout.addRow("Admission Type:", self.admission_type)
        
        self.previous_school = QLineEdit()
        self.previous_school.setPlaceholderText("Previous school name")
        admission_layout.addRow("Previous School:", self.previous_school)
        
        layout.addRow(admission_group)
        
        # Class/Section Info
        academic_group = QGroupBox("Academic Information")
        academic_layout = QFormLayout(academic_group)
        
        self.class_combo = QComboBox()
        academic_layout.addRow("Class:", self.class_combo)
        
        self.section_combo = QComboBox()
        academic_layout.addRow("Section:", self.section_combo)
        
        self.roll_number = QSpinBox()
        self.roll_number.setRange(1, 100)
        academic_layout.addRow("Roll Number:", self.roll_number)
        
        self.status = QComboBox()
        self.status.addItems(["Active", "Inactive", "Graduated", "Transferred"])
        academic_layout.addRow("Status:", self.status)
        
        layout.addRow(academic_group)
        
        return widget
    
    def create_guardian_info_tab(self):
        widget = QWidget()
        layout = QFormLayout(widget)
        layout.setSpacing(10)
        
        # Primary Guardian
        guardian_group = QGroupBox("Primary Guardian Information")
        guardian_layout = QFormLayout(guardian_group)
        
        self.guardian_name = QLineEdit()
        self.guardian_name.setPlaceholderText("Guardian's Full Name")
        guardian_layout.addRow("Name:", self.guardian_name)
        
        self.relationship = QComboBox()
        self.relationship.addItems(["Father", "Mother", "Brother", "Sister", 
                                   "Uncle", "Aunt", "Grandfather", "Grandmother"])
        guardian_layout.addRow("Relationship:", self.relationship)
        
        self.guardian_cnic = QLineEdit()
        self.guardian_cnic.setPlaceholderText("12345-1234567-1")
        guardian_layout.addRow("CNIC:", self.guardian_cnic)
        
        self.guardian_phone = QLineEdit()
        self.guardian_phone.setPlaceholderText("0300-1234567")
        guardian_layout.addRow("Phone:", self.guardian_phone)
        
        self.guardian_email = QLineEdit()
        self.guardian_email.setPlaceholderText("guardian@example.com")
        guardian_layout.addRow("Email:", self.guardian_email)
        
        self.guardian_occupation = QLineEdit()
        self.guardian_occupation.setPlaceholderText("Occupation")
        guardian_layout.addRow("Occupation:", self.guardian_occupation)
        
        self.guardian_organization = QLineEdit()
        self.guardian_organization.setPlaceholderText("Organization/Company")
        guardian_layout.addRow("Organization:", self.guardian_organization)
        
        layout.addRow(guardian_group)
        
        # Emergency Contact
        emergency_group = QGroupBox("Emergency Contact")
        emergency_layout = QFormLayout(emergency_group)
        
        self.emergency_name = QLineEdit()
        self.emergency_name.setPlaceholderText("Emergency Contact Name")
        emergency_layout.addRow("Contact Name:", self.emergency_name)
        
        self.emergency_phone = QLineEdit()
        self.emergency_phone.setPlaceholderText("0300-1234567")
        emergency_layout.addRow("Contact Phone:", self.emergency_phone)
        
        layout.addRow(emergency_group)
        
        return widget
    
    def load_class_data(self):
        """Load classes and sections"""
        try:
            # Load classes
            self.db_handler.cursor.execute("SELECT ClassID, ClassName FROM Class ORDER BY ClassName")
            classes = self.db_handler.cursor.fetchall()
            
            self.class_combo.clear()
            self.class_combo.addItem("-- Select Class --", None)
            for class_item in classes:
                self.class_combo.addItem(f"{class_item[1]} ({class_item[0]})", class_item[0])
            
            # Connect class selection
            self.class_combo.currentIndexChanged.connect(self.load_sections_for_class)
            
        except Exception as e:
            print(f"Error loading classes: {e}")
    
    def load_sections_for_class(self):
        """Load sections for selected class"""
        try:
            class_id = self.class_combo.currentData()
            if not class_id:
                return
            
            self.db_handler.cursor.execute(
                "SELECT SectionID, SectionName FROM Section WHERE ClassID = ? ORDER BY SectionName",
                class_id
            )
            sections = self.db_handler.cursor.fetchall()
            
            self.section_combo.clear()
            self.section_combo.addItem("-- Select Section --", None)
            for section in sections:
                self.section_combo.addItem(f"{section[1]} ({section[0]})", section[0])
                
        except Exception as e:
            print(f"Error loading sections: {e}")
    
    def load_existing_data(self):
        """Load existing student data"""
        if not self.student_data:
            return
        
        try:
            # Basic info
            self.student_id.setText(self.student_data[0])
            names = self.student_data[3].split() if self.student_data[3] else ["", ""]
            self.first_name.setText(names[0] if len(names) > 0 else "")
            self.last_name.setText(names[1] if len(names) > 1 else "")
            
            if self.student_data[4]:  # DOB
                self.dob.setDate(QDate.fromString(str(self.student_data[4]), "yyyy-MM-dd"))
            
            self.gender.setCurrentText(self.student_data[5] if self.student_data[5] else "Male")
            self.phone.setText(self.student_data[17] if self.student_data[17] else "")
            self.email.setText(self.student_data[18] if self.student_data[18] else "")
            self.address.setText(self.student_data[9] if self.student_data[9] else "")
            self.blood_group.setCurrentText(self.student_data[6] if self.student_data[6] else "")
            self.medical_conditions.setText(self.student_data[28] if self.student_data[28] else "")
            self.allergies.setText(self.student_data[29] if self.student_data[29] else "")
            
            # Academic info
            if self.student_data[19]:  # Admission date
                self.admission_date.setDate(QDate.fromString(str(self.student_data[19]), "yyyy-MM-dd"))
            
            self.admission_type.setCurrentText(self.student_data[24] if self.student_data[24] else "Regular")
            self.previous_school.setText(self.student_data[23] if self.student_data[23] else "")
            self.roll_number.setValue(self.student_data[22] if self.student_data[22] else 1)
            self.status.setCurrentText(self.student_data[21] if self.student_data[21] else "Active")
            
            # Class/Section
            class_id = self.student_data[20]
            section_id = self.student_data[31] if len(self.student_data) > 31 else None
            
            if class_id:
                for i in range(self.class_combo.count()):
                    if self.class_combo.itemData(i) == class_id:
                        self.class_combo.setCurrentIndex(i)
                        break
                
                # Load sections for this class
                if class_id and section_id:
                    self.load_sections_for_class()
                    for i in range(self.section_combo.count()):
                        if self.section_combo.itemData(i) == section_id:
                            self.section_combo.setCurrentIndex(i)
                            break
            
            # Guardian info (fetch from guardian table)
            self.db_handler.cursor.execute(
                "SELECT * FROM Guardian WHERE StudentID = ? AND IsPrimaryGuardian = 1",
                self.student_data[0]
            )
            guardian = self.db_handler.cursor.fetchone()
            
            if guardian:
                self.guardian_name.setText(guardian[2] if guardian[2] else "")
                self.relationship.setCurrentText(guardian[3] if guardian[3] else "Father")
                self.guardian_cnic.setText(guardian[4] if guardian[4] else "")
                self.guardian_phone.setText(guardian[8] if guardian[8] else "")
                self.guardian_email.setText(guardian[10] if guardian[10] else "")
                self.guardian_occupation.setText(guardian[5] if guardian[5] else "")
                self.guardian_organization.setText(guardian[6] if guardian[6] else "")
            
            # Emergency contact
            self.emergency_name.setText(self.student_data[30] if self.student_data[30] else "")
            self.emergency_phone.setText(self.student_data[31] if len(self.student_data) > 31 else "")
            
        except Exception as e:
            print(f"Error loading student data: {e}")
    
    def save_student(self):
        """Save student data"""
        # Validate required fields
        if not self.first_name.text() or not self.last_name.text():
            QMessageBox.warning(self, "Validation Error", "Please enter student name!")
            return
        
        if not self.guardian_name.text():
            QMessageBox.warning(self, "Validation Error", "Please enter guardian name!")
            return
        
        class_id = self.class_combo.currentData()
        section_id = self.section_combo.currentData()
        
        if not class_id or not section_id:
            QMessageBox.warning(self, "Validation Error", "Please select both class and section!")
            return
        
        try:
            # Generate or get student ID
            student_id = self.student_id.text()
            if not student_id and not self.is_edit_mode:
                # Generate new ID
                year = datetime.now().year % 100
                self.db_handler.cursor.execute("SELECT MAX(StudentID) FROM Student")
                max_id = self.db_handler.cursor.fetchone()[0]
                if max_id and max_id.startswith(f"S{year}"):
                    num = int(max_id[3:]) + 1
                else:
                    num = 1
                student_id = f"S{year:02d}{num:03d}"
            
            # Save student data
            if self.is_edit_mode:
                # Update existing student
                self.update_student(student_id, class_id, section_id)
            else:
                # Add new student
                self.add_new_student(student_id, class_id, section_id)
            
            self.accept()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save student: {str(e)}")
    
    def update_student(self, student_id, class_id, section_id):
        """Update existing student"""
        query = """
            UPDATE Student SET
                FirstName = ?, LastName = ?, DateOfBirth = ?, Gender = ?,
                BloodGroup = ?, Address = ?, Phone = ?, Email = ?,
                DateOfAdmission = ?, ClassID = ?, SectionID = ?, RollNumber = ?,
                Status = ?, PreviousSchool = ?, AdmissionType = ?,
                MedicalConditions = ?, Allergies = ?, EmergencyContactName = ?,
                EmergencyContactPhone = ?
            WHERE StudentID = ?
        """
        
        params = (
            self.first_name.text(),
            self.last_name.text(),
            self.dob.date().toString("yyyy-MM-dd"),
            self.gender.currentText(),
            self.blood_group.currentText(),
            self.address.toPlainText(),
            self.phone.text(),
            self.email.text(),
            self.admission_date.date().toString("yyyy-MM-dd"),
            class_id,
            section_id,
            self.roll_number.value(),
            self.status.currentText(),
            self.previous_school.text(),
            self.admission_type.currentText(),
            self.medical_conditions.toPlainText(),
            self.allergies.toPlainText(),
            self.emergency_name.text(),
            self.emergency_phone.text(),
            student_id
        )
        
        self.db_handler.cursor.execute(query, params)
        
        # Update or insert guardian
        self.update_guardian(student_id)
        
        self.db_handler.connection.commit()
        QMessageBox.information(self, "Success", "Student updated successfully!")
    
    def add_new_student(self, student_id, class_id, section_id):
        """Add new student"""
        query = """
            INSERT INTO Student (
                StudentID, FirstName, LastName, DateOfBirth, Gender,
                BloodGroup, Address, City, Province, Phone, Email,
                DateOfAdmission, ClassID, SectionID, RollNumber, Status,
                PreviousSchool, AdmissionType, MedicalConditions, Allergies,
                EmergencyContactName, EmergencyContactPhone
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        
        params = (
            student_id,
            self.first_name.text(),
            self.last_name.text(),
            self.dob.date().toString("yyyy-MM-dd"),
            self.gender.currentText(),
            self.blood_group.currentText(),
            self.address.toPlainText(),
            "Islamabad",  # Default city
            "ICT",  # Default province
            self.phone.text(),
            self.email.text(),
            self.admission_date.date().toString("yyyy-MM-dd"),
            class_id,
            section_id,
            self.roll_number.value(),
            self.status.currentText(),
            self.previous_school.text(),
            self.admission_type.currentText(),
            self.medical_conditions.toPlainText(),
            self.allergies.toPlainText(),
            self.emergency_name.text(),
            self.emergency_phone.text()
        )
        
        self.db_handler.cursor.execute(query, params)
        
        # Add guardian
        self.add_guardian(student_id)
        
        # Update enrollment counts
        self.update_enrollment_counts(class_id, section_id)
        
        self.db_handler.connection.commit()
        QMessageBox.information(self, "Success", f"Student {student_id} added successfully!")
    
    def update_guardian(self, student_id):
        """Update guardian information"""
        query = """
            UPDATE Guardian SET
                Name = ?, Relationship = ?, CNIC = ?, Occupation = ?,
                Organization = ?, Phone = ?, Email = ?
            WHERE StudentID = ? AND IsPrimaryGuardian = 1
        """
        
        params = (
            self.guardian_name.text(),
            self.relationship.currentText(),
            self.guardian_cnic.text() or None,
            self.guardian_occupation.text(),
            self.guardian_organization.text(),
            self.guardian_phone.text(),
            self.guardian_email.text(),
            student_id
        )
        
        self.db_handler.cursor.execute(query, params)
        
        # If no guardian exists, insert one
        if self.db_handler.cursor.rowcount == 0:
            self.add_guardian(student_id)
    
    def add_guardian(self, student_id):
        """Add new guardian"""
        guardian_id = f"G{student_id[1:]}"
        
        query = """
            INSERT INTO Guardian (
                GuardianID, StudentID, Name, Relationship, CNIC,
                Occupation, Organization, Phone, Email, IsPrimaryGuardian
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
        """
        
        params = (
            guardian_id,
            student_id,
            self.guardian_name.text(),
            self.relationship.currentText(),
            self.guardian_cnic.text() or None,
            self.guardian_occupation.text(),
            self.guardian_organization.text(),
            self.guardian_phone.text(),
            self.guardian_email.text()
        )
        
        self.db_handler.cursor.execute(query, params)
    
    def update_enrollment_counts(self, class_id, section_id):
        """Update enrollment counts for class and section"""
        try:
            # Update class enrollment
            self.db_handler.cursor.execute("""
                UPDATE Class 
                SET CurrentEnrollment = (
                    SELECT COUNT(*) 
                    FROM Student 
                    WHERE ClassID = ? AND Status = 'Active'
                )
                WHERE ClassID = ?
            """, (class_id, class_id))
            
            # Update section enrollment
            self.db_handler.cursor.execute("""
                UPDATE Section 
                SET CurrentStudents = (
                    SELECT COUNT(*) 
                    FROM Student 
                    WHERE SectionID = ? AND Status = 'Active'
                )
                WHERE SectionID = ?
            """, (section_id, section_id))
            
        except Exception as e:
            print(f"Error updating enrollment counts: {e}")