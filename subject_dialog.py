# subject_dialog.py
from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QComboBox, QDateEdit, QTextEdit,
                             QPushButton, QMessageBox, QFormLayout, 
                             QGroupBox, QTabWidget, QWidget, QSpinBox,
                             QDoubleSpinBox, QCheckBox, QGridLayout,
                             QTableWidget, QTableWidgetItem, QHeaderView,
                             QAbstractItemView)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from datetime import datetime

class SubjectDialog(QDialog):
    """Dialog for managing subjects"""
    def __init__(self, db_handler, subject_data=None, parent=None):
        super().__init__(parent)
        self.db_handler = db_handler
        self.subject_data = subject_data
        self.is_edit_mode = subject_data is not None
        self.init_ui()
    
    def init_ui(self):
        title = "Edit Subject" if self.is_edit_mode else "Add New Subject"
        self.setWindowTitle(title)
        self.setGeometry(300, 200, 600, 500)
        
        font = QFont("Segoe UI", 10)
        self.setFont(font)
        
        layout = QVBoxLayout(self)
        
        # Create form
        form_group = QGroupBox("Subject Information")
        form_layout = QFormLayout(form_group)
        form_layout.setSpacing(10)
        
        # Subject ID
        self.subject_id = QLineEdit()
        self.subject_id.setPlaceholderText("Auto-generated if new")
        form_layout.addRow("Subject ID:", self.subject_id)
        
        # Subject Code
        self.subject_code = QLineEdit()
        self.subject_code.setPlaceholderText("e.g., MATH-101")
        form_layout.addRow("Subject Code:", self.subject_code)
        
        # Subject Name
        self.subject_name = QLineEdit()
        self.subject_name.setPlaceholderText("e.g., Mathematics")
        form_layout.addRow("Subject Name:", self.subject_name)
        
        # Description
        self.description = QTextEdit()
        self.description.setMaximumHeight(80)
        self.description.setPlaceholderText("Subject description...")
        form_layout.addRow("Description:", self.description)
        
        # Subject Type
        self.subject_type = QComboBox()
        self.subject_type.addItems(["Compulsory", "Optional", "Elective", "Technical"])
        form_layout.addRow("Subject Type:", self.subject_type)
        
        # Category
        self.category = QComboBox()
        self.category.addItems(["Science", "Arts", "Commerce", "Technical", 
                               "Languages", "Religious", "Physical Education", "Other"])
        form_layout.addRow("Category:", self.category)
        
        # Marks Configuration
        marks_group = QGroupBox("Marks Configuration")
        marks_layout = QFormLayout(marks_group)
        
        self.total_marks = QSpinBox()
        self.total_marks.setRange(0, 500)
        self.total_marks.setValue(100)
        marks_layout.addRow("Total Marks:", self.total_marks)
        
        self.min_passing_marks = QSpinBox()
        self.min_passing_marks.setRange(0, 500)
        self.min_passing_marks.setValue(33)
        marks_layout.addRow("Minimum Passing Marks:", self.min_passing_marks)
        
        # Lab subject
        self.is_lab_subject = QCheckBox("This is a lab subject")
        marks_layout.addRow(self.is_lab_subject)
        
        form_layout.addRow(marks_group)
        
        layout.addWidget(form_group)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        save_text = "Update" if self.is_edit_mode else "Save"
        self.save_btn = QPushButton(save_text)
        self.save_btn.clicked.connect(self.save_subject)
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
    
    def load_existing_data(self):
        """Load existing subject data"""
        if not self.subject_data:
            return
        
        try:
            # Basic info
            self.subject_id.setText(self.subject_data[0])
            self.subject_code.setText(self.subject_data[1])
            self.subject_name.setText(self.subject_data[2])
            self.description.setText(self.subject_data[3] if self.subject_data[3] else "")
            self.subject_type.setCurrentText(self.subject_data[4] if self.subject_data[4] else "Compulsory")
            self.category.setCurrentText(self.subject_data[5] if self.subject_data[5] else "Science")
            
            # Marks
            self.total_marks.setValue(self.subject_data[7] if self.subject_data[7] else 100)
            self.min_passing_marks.setValue(self.subject_data[6] if self.subject_data[6] else 33)
            
            # Lab subject
            is_lab = self.subject_data[8] if len(self.subject_data) > 8 else False
            self.is_lab_subject.setChecked(bool(is_lab))
            
        except Exception as e:
            print(f"Error loading subject data: {e}")
    
    def save_subject(self):
        """Save subject data"""
        # Validate required fields
        if not self.subject_code.text():
            QMessageBox.warning(self, "Validation Error", "Please enter subject code!")
            return
        
        if not self.subject_name.text():
            QMessageBox.warning(self, "Validation Error", "Please enter subject name!")
            return
        
        # Validate marks
        if self.min_passing_marks.value() > self.total_marks.value():
            QMessageBox.warning(self, "Validation Error", "Minimum passing marks cannot exceed total marks!")
            return
        
        try:
            # Generate or get subject ID
            subject_id = self.subject_id.text()
            if not subject_id and not self.is_edit_mode:
                # Generate new ID
                self.db_handler.cursor.execute("SELECT MAX(SubjectID) FROM Subject")
                max_id = self.db_handler.cursor.fetchone()[0]
                if max_id and max_id.startswith("SUB"):
                    num = int(max_id[3:]) + 1
                else:
                    num = 1
                subject_id = f"SUB{num:03d}"
            
            # Save subject data
            if self.is_edit_mode:
                self.update_subject(subject_id)
            else:
                self.add_new_subject(subject_id)
            
            self.accept()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save subject: {str(e)}")
    
    def update_subject(self, subject_id):
        """Update existing subject"""
        query = """
            UPDATE Subject SET
                SubjectCode = ?, SubjectName = ?, Description = ?,
                SubjectType = ?, Category = ?, MinPassingMarks = ?,
                TotalMarks = ?, IsLabSubject = ?
            WHERE SubjectID = ?
        """
        
        params = (
            self.subject_code.text(),
            self.subject_name.text(),
            self.description.toPlainText(),
            self.subject_type.currentText(),
            self.category.currentText(),
            self.min_passing_marks.value(),
            self.total_marks.value(),
            1 if self.is_lab_subject.isChecked() else 0,
            subject_id
        )
        
        self.db_handler.cursor.execute(query, params)
        self.db_handler.connection.commit()
        
        QMessageBox.information(self, "Success", "Subject updated successfully!")
    
    def add_new_subject(self, subject_id):
        """Add new subject"""
        query = """
            INSERT INTO Subject (
                SubjectID, SubjectCode, SubjectName, Description,
                SubjectType, Category, MinPassingMarks, TotalMarks, IsLabSubject
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        
        params = (
            subject_id,
            self.subject_code.text(),
            self.subject_name.text(),
            self.description.toPlainText(),
            self.subject_type.currentText(),
            self.category.currentText(),
            self.min_passing_marks.value(),
            self.total_marks.value(),
            1 if self.is_lab_subject.isChecked() else 0
        )
        
        self.db_handler.cursor.execute(query, params)
        self.db_handler.connection.commit()
        
        QMessageBox.information(self, "Success", f"Subject {subject_id} added successfully!")