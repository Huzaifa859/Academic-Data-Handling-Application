# subject_management_tab.py
from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QTableWidget, QTableWidgetItem,
                             QHeaderView, QMessageBox, QLineEdit, QComboBox,
                             QMenu, QAction, QDialog, QVBoxLayout, QHBoxLayout,
                             QFormLayout, QGroupBox, QCheckBox)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont, QColor
from subject_dialog import SubjectDialog
import traceback

class SubjectManagementTab(QWidget):
    """Tab for managing subjects with full CRUD"""
    refresh_requested = pyqtSignal()
    
    def __init__(self, db_handler):
        super().__init__()
        self.db_handler = db_handler
        self.init_ui()
        self.load_subjects()
    
    def init_ui(self):
        layout = QVBoxLayout(self)
        
        # Toolbar
        toolbar = QHBoxLayout()
        
        self.add_subject_btn = QPushButton("Add New Subject")
        self.add_subject_btn.clicked.connect(self.add_subject)
        self.add_subject_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 16px;
                background-color: #10b981;
                color: white;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #0da271;
            }
        """)
        
        self.edit_subject_btn = QPushButton("Edit Subject")
        self.edit_subject_btn.clicked.connect(self.edit_subject)
        self.edit_subject_btn.setStyleSheet("""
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
        
        self.delete_subject_btn = QPushButton("Delete Subject")
        self.delete_subject_btn.clicked.connect(self.delete_subject)
        self.delete_subject_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 16px;
                background-color: #ef4444;
                color: white;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #dc2626;
            }
        """)
        
        self.assign_to_class_btn = QPushButton("Assign to Class")
        self.assign_to_class_btn.clicked.connect(self.assign_subject_to_class)
        self.assign_to_class_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 16px;
                background-color: #8b5cf6;
                color: white;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #7c3aed;
            }
        """)
        
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.load_subjects)
        
        # Search
        search_label = QLabel("Search:")
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by subject name, code, or category...")
        self.search_input.textChanged.connect(self.search_subjects)
        
        # Filter
        self.filter_combo = QComboBox()
        self.filter_combo.addItems(["All Subjects", "Compulsory", "Optional", "Elective", "Technical"])
        self.filter_combo.currentTextChanged.connect(self.filter_subjects)
        
        toolbar.addWidget(self.add_subject_btn)
        toolbar.addWidget(self.edit_subject_btn)
        toolbar.addWidget(self.delete_subject_btn)
        toolbar.addWidget(self.assign_to_class_btn)
        toolbar.addWidget(refresh_btn)
        toolbar.addStretch()
        toolbar.addWidget(search_label)
        toolbar.addWidget(self.search_input)
        toolbar.addWidget(QLabel("Type:"))
        toolbar.addWidget(self.filter_combo)
        
        layout.addLayout(toolbar)
        
        # Subjects table
        self.subjects_table = QTableWidget()
        self.subjects_table.setColumnCount(8)
        self.subjects_table.setHorizontalHeaderLabels([
            "Subject ID", "Subject Code", "Subject Name", "Type", 
            "Category", "Total Marks", "Passing Marks", "Lab Subject"
        ])
        self.subjects_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.subjects_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.subjects_table.setContextMenuPolicy(Qt.CustomContextMenu)
        self.subjects_table.customContextMenuRequested.connect(self.show_context_menu)
        self.subjects_table.cellDoubleClicked.connect(self.edit_subject)
        
        layout.addWidget(self.subjects_table)
    
    def load_subjects(self):
        """Load subjects from database"""
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT 
                    SubjectID, SubjectCode, SubjectName, SubjectType,
                    Category, TotalMarks, MinPassingMarks, IsLabSubject
                FROM Subject 
                ORDER BY SubjectName
            """)
            subjects = cursor.fetchall()
            cursor.close()
            
            self.subjects_table.setRowCount(len(subjects))
            
            for i, subject in enumerate(subjects):
                for j in range(8):
                    value = subject[j]
                    
                    # Handle None values
                    if value is None:
                        display_value = ""
                    # Format lab subject
                    elif j == 7:  # IsLabSubject column
                        display_value = "Yes" if value else "No"
                    else:
                        display_value = str(value) if value is not None else ""
                    
                    item = QTableWidgetItem(display_value)
                    self.subjects_table.setItem(i, j, item)
                    
                    # Color code type
                    if j == 3:  # SubjectType column
                        type_value = subject[3] if len(subject) > 3 else ""
                        if type_value == 'Compulsory':
                            item.setBackground(QColor(219, 234, 254))  # Blue
                            item.setForeground(QColor(29, 78, 216))
                        elif type_value == 'Optional':
                            item.setBackground(QColor(220, 252, 231))  # Green
                            item.setForeground(QColor(21, 128, 61))
                        elif type_value == 'Elective':
                            item.setBackground(QColor(254, 249, 195))  # Yellow
                            item.setForeground(QColor(133, 77, 14))
                        elif type_value == 'Technical':
                            item.setBackground(QColor(243, 232, 255))  # Purple
                            item.setForeground(QColor(124, 58, 237))
            
            # Emit refresh signal
            self.refresh_requested.emit()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load subjects: {str(e)}")
            traceback.print_exc()
    
    def search_subjects(self):
        """Search subjects in table"""
        search_text = self.search_input.text().lower()
        for row in range(self.subjects_table.rowCount()):
            match = False
            for col in range(self.subjects_table.columnCount()):
                item = self.subjects_table.item(row, col)
                if item and search_text in item.text().lower():
                    match = True
                    break
            self.subjects_table.setRowHidden(row, not match)
    
    def filter_subjects(self, filter_text):
        """Filter subjects by type"""
        for row in range(self.subjects_table.rowCount()):
            item = self.subjects_table.item(row, 3)  # SubjectType column
            if item:
                if filter_text == "All Subjects" or item.text() == filter_text:
                    self.subjects_table.setRowHidden(row, False)
                else:
                    self.subjects_table.setRowHidden(row, True)
    
    def show_context_menu(self, position):
        """Show context menu for subject operations"""
        menu = QMenu()
        
        edit_action = QAction("Edit Subject", self)
        edit_action.triggered.connect(self.edit_subject)
        
        delete_action = QAction("Delete Subject", self)
        delete_action.triggered.connect(self.delete_subject)
        
        assign_action = QAction("Assign to Class", self)
        assign_action.triggered.connect(self.assign_subject_to_class)
        
        view_classes_action = QAction("View Assigned Classes", self)
        view_classes_action.triggered.connect(self.view_assigned_classes)
        
        menu.addAction(edit_action)
        menu.addAction(delete_action)
        menu.addAction(assign_action)
        menu.addAction(view_classes_action)
        
        menu.exec_(self.subjects_table.viewport().mapToGlobal(position))
    
    def add_subject(self):
        """Add new subject"""
        dialog = SubjectDialog(self.db_handler, None, self)
        if dialog.exec_():
            self.load_subjects()
    
    def edit_subject(self):
        """Edit selected subject"""
        selected_row = self.subjects_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a subject to edit")
            return
        
        subject_id = self.subjects_table.item(selected_row, 0).text()
        
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("SELECT * FROM Subject WHERE SubjectID = ?", (subject_id,))
            subject = cursor.fetchone()
            cursor.close()
            
            if subject:
                dialog = SubjectDialog(self.db_handler, subject, self)
                if dialog.exec_():
                    self.load_subjects()
            else:
                QMessageBox.warning(self, "Warning", "Subject not found")
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to edit subject: {str(e)}")
            traceback.print_exc()
    
    def delete_subject(self):
        """Delete selected subject"""
        selected_row = self.subjects_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a subject to delete")
            return
        
        subject_id = self.subjects_table.item(selected_row, 0).text()
        subject_name = self.subjects_table.item(selected_row, 2).text()
        
        # Check if subject is assigned to any classes
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT COUNT(*) FROM Class_Subject WHERE SubjectID = ?
            """, (subject_id,))
            class_count = cursor.fetchone()[0]
            
            if class_count > 0:
                reply = QMessageBox.question(
                    self, "Subject Assigned to Classes",
                    f"This subject is assigned to {class_count} class(es).\n"
                    "Do you want to remove it from all classes and delete?",
                    QMessageBox.Yes | QMessageBox.No, QMessageBox.No
                )
                
                if reply == QMessageBox.No:
                    cursor.close()
                    return
            
        except Exception as e:
            print(f"Error checking class assignments: {e}")
        
        reply = QMessageBox.question(
            self, "Confirm Delete",
            f"Are you sure you want to delete subject:\n{subject_name} ({subject_id})?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                cursor = self.db_handler.connection.cursor()
                
                # Start transaction
                cursor.execute("BEGIN TRANSACTION")
                
                # Delete from Class_Subject first (foreign key constraint)
                cursor.execute("DELETE FROM Class_Subject WHERE SubjectID = ?", (subject_id,))
                
                # Delete grades for this subject
                cursor.execute("DELETE FROM Grade WHERE SubjectID = ?", (subject_id,))
                
                # Delete subject
                cursor.execute("DELETE FROM Subject WHERE SubjectID = ?", (subject_id,))
                
                # Commit transaction
                cursor.execute("COMMIT")
                self.db_handler.connection.commit()
                cursor.close()
                
                self.load_subjects()
                QMessageBox.information(self, "Success", f"Subject {subject_id} deleted successfully")
                
            except Exception as e:
                # Rollback on error
                try:
                    cursor.execute("ROLLBACK")
                except:
                    pass
                QMessageBox.critical(self, "Error", f"Failed to delete subject: {str(e)}")
                traceback.print_exc()
                try:
                    cursor.close()
                except:
                    pass
    
    def assign_subject_to_class(self):
        """Assign subject to class"""
        selected_row = self.subjects_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a subject to assign")
            return
        
        subject_id = self.subjects_table.item(selected_row, 0).text()
        subject_name = self.subjects_table.item(selected_row, 2).text()
        
        # Get all classes
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("SELECT ClassID, ClassName FROM Class ORDER BY ClassName")
            classes = cursor.fetchall()
            
            # Get already assigned classes
            cursor.execute("""
                SELECT c.ClassID, c.ClassName 
                FROM Class_Subject cs
                JOIN Class c ON cs.ClassID = c.ClassID
                WHERE cs.SubjectID = ?
            """, (subject_id,))
            assigned_classes = cursor.fetchall()
            assigned_class_ids = [c[0] for c in assigned_classes]
            
            cursor.close()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load classes: {str(e)}")
            return
        
        # Create assignment dialog
        dialog = QDialog(self)
        dialog.setWindowTitle(f"Assign {subject_name} to Classes")
        dialog.setGeometry(400, 200, 500, 400)
        
        layout = QVBoxLayout(dialog)
        
        # Title
        title_label = QLabel(f"Select classes for subject: {subject_name}")
        title_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
        layout.addWidget(title_label)
        
        # Class selection group
        class_group = QGroupBox("Available Classes")
        class_layout = QVBoxLayout(class_group)
        
        self.class_checkboxes = {}
        
        for class_item in classes:
            class_id, class_name = class_item
            checkbox = QCheckBox(f"{class_name} ({class_id})")
            checkbox.setChecked(class_id in assigned_class_ids)
            self.class_checkboxes[class_id] = checkbox
            class_layout.addWidget(checkbox)
        
        layout.addWidget(class_group)
        
        # Options group
        options_group = QGroupBox("Options")
        options_layout = QFormLayout(options_group)
        
        self.is_compulsory = QCheckBox("Compulsory Subject")
        self.is_compulsory.setChecked(True)
        options_layout.addRow(self.is_compulsory)
        
        self.weekly_periods = QComboBox()
        self.weekly_periods.addItems([str(i) for i in range(1, 11)])
        self.weekly_periods.setCurrentText("5")
        options_layout.addRow("Weekly Periods:", self.weekly_periods)
        
        layout.addWidget(options_group)
        
        # Buttons
        button_layout = QHBoxLayout()
        save_btn = QPushButton("Save Assignments")
        save_btn.clicked.connect(lambda: self.save_class_assignments(
            dialog, subject_id, subject_name
        ))
        save_btn.setStyleSheet("""
            QPushButton {
                padding: 10px 20px;
                background-color: #10b981;
                color: white;
                border-radius: 4px;
            }
        """)
        
        cancel_btn = QPushButton("Cancel")
        cancel_btn.clicked.connect(dialog.reject)
        cancel_btn.setStyleSheet("""
            QPushButton {
                padding: 10px 20px;
                background-color: #6b7280;
                color: white;
                border-radius: 4px;
            }
        """)
        
        button_layout.addWidget(save_btn)
        button_layout.addWidget(cancel_btn)
        layout.addLayout(button_layout)
        
        dialog.exec_()
    
    def save_class_assignments(self, dialog, subject_id, subject_name):
        """Save class assignments for subject"""
        try:
            cursor = self.db_handler.connection.cursor()
            
            # Start transaction
            cursor.execute("BEGIN TRANSACTION")
            
            # First, remove all existing assignments for this subject
            cursor.execute("DELETE FROM Class_Subject WHERE SubjectID = ?", (subject_id,))
            
            # Add new assignments
            assigned_count = 0
            for class_id, checkbox in self.class_checkboxes.items():
                if checkbox.isChecked():
                    cursor.execute("""
                        INSERT INTO Class_Subject (ClassID, SubjectID, IsCompulsory, WeeklyPeriods)
                        VALUES (?, ?, ?, ?)
                    """, (class_id, subject_id, 
                          1 if self.is_compulsory.isChecked() else 0,
                          int(self.weekly_periods.currentText())))
                    assigned_count += 1
            
            # Commit transaction
            cursor.execute("COMMIT")
            self.db_handler.connection.commit()
            cursor.close()
            
            dialog.accept()
            QMessageBox.information(self, "Success", 
                f"Subject assigned to {assigned_count} class(es)")
            
        except Exception as e:
            # Rollback on error
            try:
                cursor.execute("ROLLBACK")
            except:
                pass
            QMessageBox.critical(self, "Error", f"Failed to save assignments: {str(e)}")
            traceback.print_exc()
            try:
                cursor.close()
            except:
                pass
    
    def view_assigned_classes(self):
        """View classes assigned to selected subject"""
        selected_row = self.subjects_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a subject")
            return
        
        subject_id = self.subjects_table.item(selected_row, 0).text()
        subject_name = self.subjects_table.item(selected_row, 2).text()
        
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT 
                    c.ClassName, cs.IsCompulsory, cs.WeeklyPeriods,
                    COUNT(DISTINCT ta.AssignmentID) as TeacherCount
                FROM Class_Subject cs
                JOIN Class c ON cs.ClassID = c.ClassID
                LEFT JOIN Teacher_Assignment ta ON cs.ClassID = ta.ClassID AND cs.SubjectID = ta.SubjectID
                WHERE cs.SubjectID = ?
                GROUP BY c.ClassName, cs.IsCompulsory, cs.WeeklyPeriods
                ORDER BY c.ClassName
            """, (subject_id,))
            assigned_classes = cursor.fetchall()
            cursor.close()
            
            if assigned_classes:
                dialog = QDialog(self)
                dialog.setWindowTitle(f"Classes for {subject_name}")
                dialog.setGeometry(400, 200, 600, 400)
                
                layout = QVBoxLayout(dialog)
                
                # Summary
                summary_label = QLabel(f"Subject: {subject_name} | Assigned to {len(assigned_classes)} class(es)")
                summary_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
                layout.addWidget(summary_label)
                
                # Classes table
                table = QTableWidget()
                table.setRowCount(len(assigned_classes))
                table.setColumnCount(4)
                table.setHorizontalHeaderLabels([
                    "Class Name", "Compulsory", "Weekly Periods", "Teachers Assigned"
                ])
                table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
                
                for i, class_info in enumerate(assigned_classes):
                    for j in range(4):
                        value = class_info[j]
                        if j == 1:  # IsCompulsory
                            display_value = "Yes" if value else "No"
                        else:
                            display_value = str(value) if value is not None else "0"
                        
                        item = QTableWidgetItem(display_value)
                        table.setItem(i, j, item)
                        
                        # Color code compulsory status
                        if j == 1 and value:
                            item.setBackground(QColor(220, 252, 231))
                            item.setForeground(QColor(21, 128, 61))
                
                layout.addWidget(table)
                
                # Close button
                close_btn = QPushButton("Close")
                close_btn.clicked.connect(dialog.accept)
                close_btn.setStyleSheet("""
                    QPushButton {
                        padding: 10px 20px;
                        background-color: #6b7280;
                        color: white;
                        border-radius: 4px;
                    }
                """)
                layout.addWidget(close_btn, alignment=Qt.AlignRight)
                
                dialog.exec_()
            else:
                QMessageBox.information(self, "No Assignments", 
                    "This subject is not assigned to any classes.")
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load assigned classes: {str(e)}")
            traceback.print_exc()