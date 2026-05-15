# class_section_dialog.py
from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QComboBox, QPushButton, QMessageBox, 
                             QFormLayout, QGroupBox, QTableWidget, QTableWidgetItem,
                             QHeaderView, QTabWidget, QWidget, QSpinBox,
                             QDoubleSpinBox, QTextEdit)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QColor

class ClassSectionManagementDialog(QDialog):
    """Dialog for managing classes and sections"""
    def __init__(self, db_handler, parent=None):
        super().__init__(parent)
        self.db_handler = db_handler
        self.setup_ui()
        
    def setup_ui(self):
        """Initialize the UI components"""
        self.setWindowTitle("Class & Section Management")
        self.setGeometry(200, 100, 1000, 700)
        
        font = QFont("Segoe UI", 10)
        self.setFont(font)
        
        # Create main layout
        main_layout = QVBoxLayout(self)
        
        # Create tab widget for Classes and Sections
        self.tabs = QTabWidget()
        
        # Classes Tab
        self.classes_tab = self.create_classes_tab()
        self.tabs.addTab(self.classes_tab, "Classes")
        
        # Sections Tab
        self.sections_tab = self.create_sections_tab()
        self.tabs.addTab(self.sections_tab, "Sections")
        
        main_layout.addWidget(self.tabs)
        
        # Status label - MUST be created before any method uses it
        self.status_label = QLabel("Ready")
        self.status_label.setStyleSheet("""
            QLabel {
                padding: 10px;
                background-color: #f3f4f6;
                border: 1px solid #d1d5db;
                border-radius: 4px;
                color: #4b5563;
            }
        """)
        main_layout.addWidget(self.status_label)
        
        # Close button
        close_btn = QPushButton("Close")
        close_btn.clicked.connect(self.close)
        close_btn.setStyleSheet("""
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
        
        main_layout.addWidget(close_btn, alignment=Qt.AlignRight)
        
        # Load initial data
        self.load_classes_table()
        self.load_sections_table()
        
    def create_classes_tab(self):
        """Create the classes management tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Toolbar
        toolbar = QHBoxLayout()
        
        self.add_class_btn = QPushButton("Add New Class")
        self.add_class_btn.clicked.connect(self.show_add_class_dialog)
        self.add_class_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 16px;
                background-color: #10b981;
                color: white;
                border-radius: 4px;
                font-weight: 600;
            }
            QPushButton:hover {
                background-color: #0da271;
            }
        """)
        
        self.edit_class_btn = QPushButton("Edit Class")
        self.edit_class_btn.clicked.connect(self.edit_class)
        self.edit_class_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 16px;
                background-color: #3b82f6;
                color: white;
                border-radius: 4px;
                font-weight: 600;
            }
            QPushButton:hover {
                background-color: #2563eb;
            }
        """)
        
        self.delete_class_btn = QPushButton("Delete Class")
        self.delete_class_btn.clicked.connect(self.delete_class)
        self.delete_class_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 16px;
                background-color: #ef4444;
                color: white;
                border-radius: 4px;
                font-weight: 600;
            }
            QPushButton:hover {
                background-color: #dc2626;
            }
        """)
        
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.load_classes_table)
        refresh_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 16px;
                background-color: #6b7280;
                color: white;
                border-radius: 4px;
                font-weight: 600;
            }
            QPushButton:hover {
                background-color: #4b5563;
            }
        """)
        
        toolbar.addWidget(self.add_class_btn)
        toolbar.addWidget(self.edit_class_btn)
        toolbar.addWidget(self.delete_class_btn)
        toolbar.addWidget(refresh_btn)
        toolbar.addStretch()
        
        layout.addLayout(toolbar)
        
        # Classes table
        self.classes_table = QTableWidget()
        self.classes_table.setColumnCount(8)
        self.classes_table.setHorizontalHeaderLabels([
            "Class ID", "Class Name", "Level", "Total Seats", 
            "Current Enrollment", "Vacant Seats", "Monthly Fee", "Annual Fee"
        ])
        self.classes_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.classes_table.setSelectionBehavior(QTableWidget.SelectRows)
        
        layout.addWidget(self.classes_table)
        
        return widget
    
    def create_sections_tab(self):
        """Create the sections management tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Toolbar
        toolbar = QHBoxLayout()
        
        self.add_section_btn = QPushButton("Add New Section")
        self.add_section_btn.clicked.connect(self.show_add_section_dialog)
        self.add_section_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 16px;
                background-color: #10b981;
                color: white;
                border-radius: 4px;
                font-weight: 600;
            }
            QPushButton:hover {
                background-color: #0da271;
            }
        """)
        
        self.edit_section_btn = QPushButton("Edit Section")
        self.edit_section_btn.clicked.connect(self.edit_section)
        self.edit_section_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 16px;
                background-color: #3b82f6;
                color: white;
                border-radius: 4px;
                font-weight: 600;
            }
            QPushButton:hover {
                background-color: #2563eb;
            }
        """)
        
        self.delete_section_btn = QPushButton("Delete Section")
        self.delete_section_btn.clicked.connect(self.delete_section)
        self.delete_section_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 16px;
                background-color: #ef4444;
                color: white;
                border-radius: 4px;
                font-weight: 600;
            }
            QPushButton:hover {
                background-color: #dc2626;
            }
        """)
        
        refresh_sections_btn = QPushButton("Refresh")
        refresh_sections_btn.clicked.connect(self.load_sections_table)
        refresh_sections_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 16px;
                background-color: #6b7280;
                color: white;
                border-radius: 4px;
                font-weight: 600;
            }
            QPushButton:hover {
                background-color: #4b5563;
            }
        """)
        
        toolbar.addWidget(self.add_section_btn)
        toolbar.addWidget(self.edit_section_btn)
        toolbar.addWidget(self.delete_section_btn)
        toolbar.addWidget(refresh_sections_btn)
        toolbar.addStretch()
        
        # Class filter for sections
        filter_layout = QHBoxLayout()
        filter_layout.addWidget(QLabel("Filter by Class:"))
        
        self.class_filter_combo = QComboBox()
        self.load_classes_for_filter()
        self.class_filter_combo.currentIndexChanged.connect(self.load_sections_table)
        
        filter_layout.addWidget(self.class_filter_combo)
        filter_layout.addStretch()
        
        layout.addLayout(toolbar)
        layout.addLayout(filter_layout)
        
        # Sections table
        self.sections_table = QTableWidget()
        self.sections_table.setColumnCount(7)
        self.sections_table.setHorizontalHeaderLabels([
            "Section ID", "Section Name", "Class", "Room Number", 
            "Max Students", "Current Students", "Vacant Seats"
        ])
        self.sections_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.sections_table.setSelectionBehavior(QTableWidget.SelectRows)
        
        layout.addWidget(self.sections_table)
        
        return widget
    
    def load_classes_for_filter(self):
        """Load classes into filter combo box"""
        try:
            self.class_filter_combo.clear()
            self.class_filter_combo.addItem("All Classes", None)
            
            cursor = self.db_handler.connection.cursor()
            cursor.execute("SELECT ClassID, ClassName FROM Class ORDER BY ClassName")
            classes = cursor.fetchall()
            cursor.close()
            
            for class_item in classes:
                self.class_filter_combo.addItem(f"{class_item[1]} ({class_item[0]})", class_item[0])
                
        except Exception as e:
            print(f"Error loading classes for filter: {e}")
    
    def load_classes_table(self):
        """Load classes into table"""
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT 
                    ClassID, ClassName, Level, TotalSeats, CurrentEnrollment,
                    MonthlyFee, AnnualFee
                FROM Class 
                ORDER BY 
                    CASE Level 
                        WHEN 'Pre-Nursery' THEN 1
                        WHEN 'Nursery' THEN 2
                        WHEN 'KG' THEN 3
                        WHEN 'Montessori' THEN 4
                        WHEN 'Primary' THEN 5
                        WHEN 'Middle' THEN 6
                        WHEN 'Matric' THEN 7
                        WHEN 'Intermediate' THEN 8
                        WHEN 'Religious' THEN 9
                        WHEN 'Technical' THEN 10
                        WHEN 'Arts' THEN 11
                        ELSE 12
                    END, ClassName
            """)
            classes = cursor.fetchall()
            cursor.close()
            
            self.classes_table.setRowCount(len(classes))
            
            for i, class_item in enumerate(classes):
                # Calculate vacant seats
                total_seats = class_item[3] if class_item[3] else 0
                current_enrollment = class_item[4] if class_item[4] else 0
                vacant_seats = max(0, total_seats - current_enrollment)
                
                # Color based on vacancy
                vacancy_color = QColor(220, 252, 231) if vacant_seats > 0 else QColor(254, 226, 226)
                
                # Class ID
                id_item = QTableWidgetItem(str(class_item[0]))
                id_item.setBackground(vacancy_color)
                self.classes_table.setItem(i, 0, id_item)
                
                # Class Name
                name_item = QTableWidgetItem(str(class_item[1]))
                name_item.setBackground(vacancy_color)
                self.classes_table.setItem(i, 1, name_item)
                
                # Level
                level_item = QTableWidgetItem(str(class_item[2]))
                level_item.setBackground(vacancy_color)
                self.classes_table.setItem(i, 2, level_item)
                
                # Total Seats
                seats_item = QTableWidgetItem(str(total_seats))
                seats_item.setBackground(vacancy_color)
                self.classes_table.setItem(i, 3, seats_item)
                
                # Current Enrollment
                enrollment_item = QTableWidgetItem(str(current_enrollment))
                enrollment_item.setBackground(vacancy_color)
                self.classes_table.setItem(i, 4, enrollment_item)
                
                # Vacant Seats
                vacant_item = QTableWidgetItem(str(vacant_seats))
                if vacant_seats == 0:
                    vacant_item.setForeground(QColor(185, 28, 28))
                else:
                    vacant_item.setForeground(QColor(21, 128, 61))
                vacant_item.setBackground(vacancy_color)
                self.classes_table.setItem(i, 5, vacant_item)
                
                # Monthly Fee
                monthly_fee = class_item[5] if class_item[5] else 0
                fee_item = QTableWidgetItem(f"PKR {monthly_fee:,.2f}")
                fee_item.setBackground(vacancy_color)
                self.classes_table.setItem(i, 6, fee_item)
                
                # Annual Fee
                annual_fee = class_item[6] if class_item[6] else 0
                annual_item = QTableWidgetItem(f"PKR {annual_fee:,.2f}")
                annual_item.setBackground(vacancy_color)
                self.classes_table.setItem(i, 7, annual_item)
            
            if hasattr(self, 'status_label'):
                self.status_label.setText(f"Loaded {len(classes)} classes")
                self.status_label.setStyleSheet("""
                    QLabel {
                        padding: 10px;
                        background-color: #d1fae5;
                        border: 1px solid #a7f3d0;
                        border-radius: 4px;
                        color: #065f46;
                    }
                """)
            
        except Exception as e:
            if hasattr(self, 'status_label'):
                self.status_label.setText(f"Error loading classes: {str(e)}")
                self.status_label.setStyleSheet("""
                    QLabel {
                        padding: 10px;
                        background-color: #fee2e2;
                        border: 1px solid #fecaca;
                        border-radius: 4px;
                        color: #991b1b;
                    }
                """)
    
    def load_sections_table(self):
        """Load sections into table"""
        try:
            class_id = self.class_filter_combo.currentData()
            
            if class_id:
                cursor = self.db_handler.connection.cursor()
                cursor.execute("""
                    SELECT 
                        s.SectionID, s.SectionName, c.ClassName, 
                        s.RoomNumber, s.MaxStudents, s.CurrentStudents
                    FROM Section s
                    JOIN Class c ON s.ClassID = c.ClassID
                    WHERE s.ClassID = ?
                    ORDER BY c.ClassName, s.SectionName
                """, (class_id,))
            else:
                cursor = self.db_handler.connection.cursor()
                cursor.execute("""
                    SELECT 
                        s.SectionID, s.SectionName, c.ClassName, 
                        s.RoomNumber, s.MaxStudents, s.CurrentStudents
                    FROM Section s
                    JOIN Class c ON s.ClassID = c.ClassID
                    ORDER BY c.ClassName, s.SectionName
                """)
            
            sections = cursor.fetchall()
            cursor.close()
            
            self.sections_table.setRowCount(len(sections))
            
            for i, section in enumerate(sections):
                # Calculate vacant seats
                max_students = section[4] if section[4] else 0
                current_students = section[5] if section[5] else 0
                vacant_seats = max(0, max_students - current_students)
                
                # Color based on vacancy
                vacancy_color = QColor(220, 252, 231) if vacant_seats > 0 else QColor(254, 226, 226)
                
                # Section ID
                id_item = QTableWidgetItem(str(section[0]))
                id_item.setBackground(vacancy_color)
                self.sections_table.setItem(i, 0, id_item)
                
                # Section Name
                name_item = QTableWidgetItem(str(section[1]))
                name_item.setBackground(vacancy_color)
                self.sections_table.setItem(i, 1, name_item)
                
                # Class Name
                class_item = QTableWidgetItem(str(section[2]))
                class_item.setBackground(vacancy_color)
                self.sections_table.setItem(i, 2, class_item)
                
                # Room Number
                room_item = QTableWidgetItem(str(section[3]) if section[3] else "")
                room_item.setBackground(vacancy_color)
                self.sections_table.setItem(i, 3, room_item)
                
                # Max Students
                max_item = QTableWidgetItem(str(max_students))
                max_item.setBackground(vacancy_color)
                self.sections_table.setItem(i, 4, max_item)
                
                # Current Students
                current_item = QTableWidgetItem(str(current_students))
                current_item.setBackground(vacancy_color)
                self.sections_table.setItem(i, 5, current_item)
                
                # Vacant Seats
                vacant_item = QTableWidgetItem(str(vacant_seats))
                if vacant_seats == 0:
                    vacant_item.setForeground(QColor(185, 28, 28))
                else:
                    vacant_item.setForeground(QColor(21, 128, 61))
                vacant_item.setBackground(vacancy_color)
                self.sections_table.setItem(i, 6, vacant_item)
            
            filter_text = "for selected class" if class_id else "from all classes"
            if hasattr(self, 'status_label'):
                self.status_label.setText(f"Loaded {len(sections)} sections {filter_text}")
                self.status_label.setStyleSheet("""
                    QLabel {
                        padding: 10px;
                        background-color: #d1fae5;
                        border: 1px solid #a7f3d0;
                        border-radius: 4px;
                        color: #065f46;
                    }
                """)
            
        except Exception as e:
            if hasattr(self, 'status_label'):
                self.status_label.setText(f"Error loading sections: {str(e)}")
                self.status_label.setStyleSheet("""
                    QLabel {
                        padding: 10px;
                        background-color: #fee2e2;
                        border: 1px solid #fecaca;
                        border-radius: 4px;
                        color: #991b1b;
                    }
                """)
    
    def show_add_class_dialog(self):
        """Show dialog to add new class"""
        dialog = ClassDialog(self.db_handler, None, self)
        if dialog.exec_():
            self.load_classes_table()
            self.load_classes_for_filter()  # Refresh filter combo
            if hasattr(self, 'status_label'):
                self.status_label.setText("Class added successfully")
    
    def edit_class(self):
        """Edit selected class"""
        selected_row = self.classes_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a class to edit")
            return
        
        class_id = self.classes_table.item(selected_row, 0).text()
        
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("SELECT * FROM Class WHERE ClassID = ?", (class_id,))
            class_data = cursor.fetchone()
            cursor.close()
            
            if class_data:
                dialog = ClassDialog(self.db_handler, class_data, self)
                if dialog.exec_():
                    self.load_classes_table()
                    self.load_classes_for_filter()
                    if hasattr(self, 'status_label'):
                        self.status_label.setText("Class updated successfully")
            else:
                QMessageBox.warning(self, "Warning", "Class not found")
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to edit class: {str(e)}")
    
    def delete_class(self):
        """Delete selected class"""
        selected_row = self.classes_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a class to delete")
            return
        
        class_id = self.classes_table.item(selected_row, 0).text()
        class_name = self.classes_table.item(selected_row, 1).text()
        
        # Check if class has students
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("SELECT COUNT(*) FROM Student WHERE ClassID = ? AND Status = 'Active'", (class_id,))
            student_count = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM Section WHERE ClassID = ?", (class_id,))
            section_count = cursor.fetchone()[0]
            cursor.close()
            
            if student_count > 0:
                QMessageBox.warning(self, "Cannot Delete", 
                    f"Cannot delete class '{class_name}' because it has {student_count} active students.\n"
                    f"Please transfer or deactivate all students first.")
                return
            
            if section_count > 0:
                QMessageBox.warning(self, "Cannot Delete", 
                    f"Cannot delete class '{class_name}' because it has {section_count} sections.\n"
                    f"Please delete all sections first.")
                return
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error checking class dependencies: {str(e)}")
            return
        
        reply = QMessageBox.question(
            self, "Confirm Delete",
            f"Are you sure you want to delete class:\n{class_name} ({class_id})?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                cursor = self.db_handler.connection.cursor()
                cursor.execute("DELETE FROM Class WHERE ClassID = ?", (class_id,))
                self.db_handler.connection.commit()
                cursor.close()
                
                self.load_classes_table()
                self.load_classes_for_filter()
                if hasattr(self, 'status_label'):
                    self.status_label.setText(f"Class '{class_name}' deleted successfully")
                
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to delete class: {str(e)}")
    
    def show_add_section_dialog(self):
        """Show dialog to add new section"""
        dialog = SectionDialog(self.db_handler, None, self)
        if dialog.exec_():
            self.load_sections_table()
            if hasattr(self, 'status_label'):
                self.status_label.setText("Section added successfully")
    
    def edit_section(self):
        """Edit selected section"""
        selected_row = self.sections_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a section to edit")
            return
        
        section_id = self.sections_table.item(selected_row, 0).text()
        
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("SELECT * FROM Section WHERE SectionID = ?", (section_id,))
            section_data = cursor.fetchone()
            cursor.close()
            
            if section_data:
                dialog = SectionDialog(self.db_handler, section_data, self)
                if dialog.exec_():
                    self.load_sections_table()
                    if hasattr(self, 'status_label'):
                        self.status_label.setText("Section updated successfully")
            else:
                QMessageBox.warning(self, "Warning", "Section not found")
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to edit section: {str(e)}")
    
    def delete_section(self):
        """Delete selected section"""
        selected_row = self.sections_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a section to delete")
            return
        
        section_id = self.sections_table.item(selected_row, 0).text()
        section_name = self.sections_table.item(selected_row, 1).text()
        class_name = self.sections_table.item(selected_row, 2).text()
        
        # Check if section has students
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("SELECT COUNT(*) FROM Student WHERE SectionID = ? AND Status = 'Active'", (section_id,))
            student_count = cursor.fetchone()[0]
            cursor.close()
            
            if student_count > 0:
                QMessageBox.warning(self, "Cannot Delete", 
                    f"Cannot delete section '{section_name}' because it has {student_count} active students.\n"
                    f"Please transfer or deactivate all students first.")
                return
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error checking section dependencies: {str(e)}")
            return
        
        reply = QMessageBox.question(
            self, "Confirm Delete",
            f"Are you sure you want to delete section:\n{section_name} of {class_name} ({section_id})?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                cursor = self.db_handler.connection.cursor()
                cursor.execute("DELETE FROM Section WHERE SectionID = ?", (section_id,))
                self.db_handler.connection.commit()
                cursor.close()
                
                self.load_sections_table()
                if hasattr(self, 'status_label'):
                    self.status_label.setText(f"Section '{section_name}' deleted successfully")
                
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to delete section: {str(e)}")


class ClassDialog(QDialog):
    """Dialog for adding/editing classes"""
    def __init__(self, db_handler, class_data=None, parent=None):
        super().__init__(parent)
        self.db_handler = db_handler
        self.class_data = class_data
        self.is_edit_mode = class_data is not None
        self.setup_ui()
        
    def setup_ui(self):
        """Initialize the UI"""
        title = "Edit Class" if self.is_edit_mode else "Add New Class"
        self.setWindowTitle(title)
        self.setGeometry(300, 200, 500, 550)
        
        font = QFont("Segoe UI", 10)
        self.setFont(font)
        
        layout = QVBoxLayout(self)
        
        # Class Information Group
        info_group = QGroupBox("Class Information")
        form_layout = QFormLayout(info_group)
        form_layout.setSpacing(10)
        
        # Class ID
        self.class_id = QLineEdit()
        self.class_id.setPlaceholderText("Auto-generated if new")
        if self.is_edit_mode:
            self.class_id.setText(self.class_data[0])
            self.class_id.setReadOnly(True)
        form_layout.addRow("Class ID:", self.class_id)
        
        # Class Name
        self.class_name = QLineEdit()
        self.class_name.setPlaceholderText("e.g., Class 1, Nursery, etc.")
        if self.is_edit_mode:
            self.class_name.setText(self.class_data[1])
        form_layout.addRow("Class Name:", self.class_name)
        
        # Level
        self.level = QComboBox()
        self.level.addItems([
            "Pre-Nursery", "Nursery", "KG", "Montessori", 
            "Primary", "Middle", "Matric", "Intermediate",
            "Religious", "Technical", "Arts", "Other"
        ])
        if self.is_edit_mode:
            index = self.level.findText(self.class_data[2])
            if index >= 0:
                self.level.setCurrentIndex(index)
        form_layout.addRow("Level:", self.level)
        
        # Description
        self.description = QTextEdit()
        self.description.setMaximumHeight(60)
        self.description.setPlaceholderText("Brief description of the class...")
        if self.is_edit_mode and self.class_data[3]:
            self.description.setText(self.class_data[3])
        form_layout.addRow("Description:", self.description)
        
        # Age Range
        age_layout = QHBoxLayout()
        self.min_age = QSpinBox()
        self.min_age.setRange(2, 25)
        self.min_age.setValue(5)
        
        self.max_age = QSpinBox()
        self.max_age.setRange(2, 25)
        self.max_age.setValue(10)
        
        age_layout.addWidget(self.min_age)
        age_layout.addWidget(QLabel("to"))
        age_layout.addWidget(self.max_age)
        age_layout.addStretch()
        
        form_layout.addRow("Age Range:", age_layout)
        
        # Seats Information
        seats_group = QGroupBox("Seats Information")
        seats_layout = QFormLayout(seats_group)
        
        self.total_seats = QSpinBox()
        self.total_seats.setRange(1, 200)
        self.total_seats.setValue(40)
        if self.is_edit_mode:
            self.total_seats.setValue(self.class_data[6] or 40)
        seats_layout.addRow("Total Seats:", self.total_seats)
        
        if self.is_edit_mode:
            self.current_enrollment = QSpinBox()
            self.current_enrollment.setRange(0, self.total_seats.value())
            self.current_enrollment.setValue(self.class_data[7] or 0)
            self.current_enrollment.setReadOnly(True)
            seats_layout.addRow("Current Enrollment:", self.current_enrollment)
        
        layout.addWidget(info_group)
        layout.addWidget(seats_group)
        
        # Fees Information
        fees_group = QGroupBox("Fee Structure")
        fees_layout = QFormLayout(fees_group)
        
        self.monthly_fee = QDoubleSpinBox()
        self.monthly_fee.setRange(0, 100000)
        self.monthly_fee.setValue(4000.00)
        self.monthly_fee.setPrefix("PKR ")
        self.monthly_fee.setDecimals(2)
        if self.is_edit_mode:
            self.monthly_fee.setValue(self.class_data[8] or 4000.00)
        fees_layout.addRow("Monthly Fee:", self.monthly_fee)
        
        self.annual_fee = QDoubleSpinBox()
        self.annual_fee.setRange(0, 1000000)
        self.annual_fee.setValue(40000.00)
        self.annual_fee.setPrefix("PKR ")
        self.annual_fee.setDecimals(2)
        if self.is_edit_mode:
            self.annual_fee.setValue(self.class_data[9] or 40000.00)
        fees_layout.addRow("Annual Fee:", self.annual_fee)
        
        layout.addWidget(fees_group)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        save_text = "Update" if self.is_edit_mode else "Save"
        self.save_btn = QPushButton(save_text)
        self.save_btn.clicked.connect(self.save_class)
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
        
    def save_class(self):
        """Save class information"""
        # Validate inputs
        if not self.class_name.text():
            QMessageBox.warning(self, "Validation Error", "Please enter class name!")
            return
        
        if self.min_age.value() > self.max_age.value():
            QMessageBox.warning(self, "Validation Error", "Minimum age cannot be greater than maximum age!")
            return
        
        if self.total_seats.value() <= 0:
            QMessageBox.warning(self, "Validation Error", "Total seats must be greater than 0!")
            return
        
        try:
            if self.is_edit_mode:
                self.update_class()
            else:
                self.add_new_class()
                
            self.accept()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save class: {str(e)}")
    
    def add_new_class(self):
        """Add new class to database"""
        # Generate class ID if not provided
        class_id = self.class_id.text()
        if not class_id:
            # Find next available ID
            cursor = self.db_handler.connection.cursor()
            cursor.execute("SELECT MAX(ClassID) FROM Class")
            max_id = cursor.fetchone()[0]
            cursor.close()
            
            if max_id and max_id.startswith('C'):
                try:
                    num = int(max_id[1:]) + 1
                except:
                    num = 1
            else:
                num = 1
            
            class_id = f"C{num:03d}"
        
        # Insert class
        query = """
            INSERT INTO Class (
                ClassID, ClassName, Level, Description, MinAge, MaxAge,
                TotalSeats, CurrentEnrollment, MonthlyFee, AnnualFee,
                CreatedBy, CreatedDate
            ) VALUES (?, ?, ?, ?, ?, ?, ?, 0, ?, ?, 'Admin', GETDATE())
        """
        
        params = (
            class_id,
            self.class_name.text(),
            self.level.currentText(),
            self.description.toPlainText() or None,
            self.min_age.value(),
            self.max_age.value(),
            self.total_seats.value(),
            float(self.monthly_fee.value()),
            float(self.annual_fee.value())
        )
        
        cursor = self.db_handler.connection.cursor()
        cursor.execute(query, params)
        self.db_handler.connection.commit()
        cursor.close()
        
        QMessageBox.information(self, "Success", f"Class '{self.class_name.text()}' added successfully with ID: {class_id}")
    
    def update_class(self):
        """Update existing class"""
        class_id = self.class_id.text()
        
        query = """
            UPDATE Class SET
                ClassName = ?, Level = ?, Description = ?, MinAge = ?, MaxAge = ?,
                TotalSeats = ?, MonthlyFee = ?, AnnualFee = ?
            WHERE ClassID = ?
        """
        
        params = (
            self.class_name.text(),
            self.level.currentText(),
            self.description.toPlainText() or None,
            self.min_age.value(),
            self.max_age.value(),
            self.total_seats.value(),
            float(self.monthly_fee.value()),
            float(self.annual_fee.value()),
            class_id
        )
        
        cursor = self.db_handler.connection.cursor()
        cursor.execute(query, params)
        self.db_handler.connection.commit()
        cursor.close()
        
        QMessageBox.information(self, "Success", f"Class '{self.class_name.text()}' updated successfully")


class SectionDialog(QDialog):
    """Dialog for adding/editing sections"""
    def __init__(self, db_handler, section_data=None, parent=None):
        super().__init__(parent)
        self.db_handler = db_handler
        self.section_data = section_data
        self.is_edit_mode = section_data is not None
        self.setup_ui()
        self.load_classes()
        
    def setup_ui(self):
        """Initialize the UI"""
        title = "Edit Section" if self.is_edit_mode else "Add New Section"
        self.setWindowTitle(title)
        self.setGeometry(300, 200, 500, 450)
        
        font = QFont("Segoe UI", 10)
        self.setFont(font)
        
        layout = QVBoxLayout(self)
        
        # Section Information Group
        info_group = QGroupBox("Section Information")
        form_layout = QFormLayout(info_group)
        form_layout.setSpacing(10)
        
        # Section ID
        self.section_id = QLineEdit()
        self.section_id.setPlaceholderText("Auto-generated if new")
        if self.is_edit_mode:
            self.section_id.setText(self.section_data[0])
            self.section_id.setReadOnly(True)
        form_layout.addRow("Section ID:", self.section_id)
        
        # Class Selection
        self.class_combo = QComboBox()
        form_layout.addRow("Class:", self.class_combo)
        
        # Section Name
        self.section_name = QLineEdit()
        self.section_name.setPlaceholderText("e.g., Section A, Morning, etc.")
        if self.is_edit_mode:
            self.section_name.setText(self.section_data[2])
        form_layout.addRow("Section Name:", self.section_name)
        
        # Section Code
        self.section_code = QLineEdit()
        self.section_code.setPlaceholderText("e.g., A, B, M, etc.")
        self.section_code.setMaxLength(5)
        if self.is_edit_mode:
            self.section_code.setText(self.section_data[3] or "")
        form_layout.addRow("Section Code:", self.section_code)
        
        # Room Number
        self.room_number = QLineEdit()
        self.room_number.setPlaceholderText("e.g., Room 101, Lab 2, etc.")
        if self.is_edit_mode:
            self.room_number.setText(self.section_data[5] or "")
        form_layout.addRow("Room Number:", self.room_number)
        
        layout.addWidget(info_group)
        
        # Capacity Information
        capacity_group = QGroupBox("Capacity Information")
        capacity_layout = QFormLayout(capacity_group)
        
        self.max_students = QSpinBox()
        self.max_students.setRange(1, 100)
        self.max_students.setValue(40)
        if self.is_edit_mode:
            self.max_students.setValue(self.section_data[6] or 40)
        capacity_layout.addRow("Maximum Students:", self.max_students)
        
        if self.is_edit_mode:
            self.current_students = QSpinBox()
            self.current_students.setRange(0, self.max_students.value())
            self.current_students.setValue(self.section_data[7] or 0)
            self.current_students.setReadOnly(True)
            capacity_layout.addRow("Current Students:", self.current_students)
            
            # Calculate and show vacant seats
            vacant_seats = max(0, self.max_students.value() - self.current_students.value())
            vacant_label = QLabel(f"Vacant Seats: {vacant_seats}")
            if vacant_seats == 0:
                vacant_label.setStyleSheet("color: #dc2626; font-weight: bold;")
            else:
                vacant_label.setStyleSheet("color: #059669; font-weight: bold;")
            capacity_layout.addRow("", vacant_label)
        
        layout.addWidget(capacity_group)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        save_text = "Update" if self.is_edit_mode else "Save"
        self.save_btn = QPushButton(save_text)
        self.save_btn.clicked.connect(self.save_section)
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
            self.load_section_data()
    
    def load_classes(self):
        """Load classes into combo box"""
        try:
            self.class_combo.clear()
            
            cursor = self.db_handler.connection.cursor()
            cursor.execute("SELECT ClassID, ClassName FROM Class ORDER BY ClassName")
            classes = cursor.fetchall()
            cursor.close()
            
            for class_item in classes:
                self.class_combo.addItem(f"{class_item[1]} ({class_item[0]})", class_item[0])
                
        except Exception as e:
            print(f"Error loading classes: {e}")
    
    def load_section_data(self):
        """Load existing section data"""
        if not self.section_data:
            return
        
        try:
            # Set class in combo box
            class_id = self.section_data[1]
            for i in range(self.class_combo.count()):
                if self.class_combo.itemData(i) == class_id:
                    self.class_combo.setCurrentIndex(i)
                    break
            
            # Disable class selection for editing
            self.class_combo.setEnabled(False)
            
        except Exception as e:
            print(f"Error loading section data: {e}")
    
    def save_section(self):
        """Save section information"""
        # Validate inputs
        if not self.section_name.text():
            QMessageBox.warning(self, "Validation Error", "Please enter section name!")
            return
        
        if self.max_students.value() <= 0:
            QMessageBox.warning(self, "Validation Error", "Maximum students must be greater than 0!")
            return
        
        class_id = self.class_combo.currentData()
        if not class_id:
            QMessageBox.warning(self, "Validation Error", "Please select a class!")
            return
        
        try:
            if self.is_edit_mode:
                self.update_section(class_id)
            else:
                self.add_new_section(class_id)
                
            self.accept()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save section: {str(e)}")
    
    def add_new_section(self, class_id):
        """Add new section to database"""
        # Generate section ID if not provided
        section_id = self.section_id.text()
        if not section_id:
            # Find next available ID
            cursor = self.db_handler.connection.cursor()
            cursor.execute("SELECT MAX(SectionID) FROM Section")
            max_id = cursor.fetchone()[0]
            cursor.close()
            
            if max_id and max_id.startswith('SEC'):
                try:
                    num = int(max_id[3:]) + 1
                except:
                    num = 1
            else:
                num = 1
            
            section_id = f"SEC{num:03d}"
        
        # Check if section with same name exists in this class
        cursor = self.db_handler.connection.cursor()
        cursor.execute("""
            SELECT COUNT(*) FROM Section 
            WHERE ClassID = ? AND SectionName = ?
        """, (class_id, self.section_name.text()))
        count = cursor.fetchone()[0]
        
        if count > 0:
            cursor.close()
            QMessageBox.warning(self, "Duplicate Section", 
                f"A section named '{self.section_name.text()}' already exists in this class!")
            return
        
        # Insert section
        query = """
            INSERT INTO Section (
                SectionID, ClassID, SectionName, SectionCode, 
                RoomNumber, MaxStudents, CurrentStudents
            ) VALUES (?, ?, ?, ?, ?, ?, 0)
        """
        
        params = (
            section_id,
            class_id,
            self.section_name.text(),
            self.section_code.text() or None,
            self.room_number.text() or None,
            self.max_students.value()
        )
        
        cursor.execute(query, params)
        self.db_handler.connection.commit()
        cursor.close()
        
        QMessageBox.information(self, "Success", 
            f"Section '{self.section_name.text()}' added successfully with ID: {section_id}")
    
    def update_section(self, class_id):
        """Update existing section"""
        section_id = self.section_id.text()
        
        # Check if section with same name exists in this class (excluding current section)
        cursor = self.db_handler.connection.cursor()
        cursor.execute("""
            SELECT COUNT(*) FROM Section 
            WHERE ClassID = ? AND SectionName = ? AND SectionID != ?
        """, (class_id, self.section_name.text(), section_id))
        count = cursor.fetchone()[0]
        
        if count > 0:
            cursor.close()
            QMessageBox.warning(self, "Duplicate Section", 
                f"A section named '{self.section_name.text()}' already exists in this class!")
            return
        
        query = """
            UPDATE Section SET
                SectionName = ?, SectionCode = ?, RoomNumber = ?, 
                MaxStudents = ?
            WHERE SectionID = ?
        """
        
        params = (
            self.section_name.text(),
            self.section_code.text() or None,
            self.room_number.text() or None,
            self.max_students.value(),
            section_id
        )
        
        cursor.execute(query, params)
        self.db_handler.connection.commit()
        cursor.close()
        
        QMessageBox.information(self, "Success", f"Section '{self.section_name.text()}' updated successfully")