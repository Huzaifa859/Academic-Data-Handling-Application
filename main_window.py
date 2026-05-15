# main_window.py (updated with complete functionality) - ENHANCED UI
from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QLabel, QTabWidget, QMessageBox,
                             QTableWidget, QTableWidgetItem, QHeaderView,
                             QGroupBox, QFormLayout, QMenuBar, QMenu, QAction,
                             QStatusBar, QToolBar, QSplitter, QFrame, QLineEdit,
                             QDialog, QDialogButtonBox, QComboBox, QGridLayout,
                             QDateEdit, QSpinBox, QTextEdit,QCheckBox)
from PyQt5.QtCore import Qt, QSize, QDate
from PyQt5.QtGui import QFont, QIcon, QPalette, QColor
from transaction_dialogs import (AddStudentTransactionDialog, 
                                FeePaymentDialog, BulkAttendanceDialog)
from teacher_dialog import TeacherDialog
from student_dialog import StudentDialog
from class_section_dialog import ClassSectionManagementDialog
from exam_dialog import ExamDialog
from grade_dialog import GradeDialog
from subject_dialog import SubjectDialog
from datetime import datetime
import traceback

class MainWindow(QMainWindow):
    def __init__(self, user_info, db_handler):
        super().__init__()
        self.user_info = user_info
        self.db_handler = db_handler
        self.current_student_id = None  # Track student being edited
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle(f"Pakistani Academic Management System - {self.user_info['user_type']}")
        self.setGeometry(80, 40, 1500, 850)
        
        # Set professional font
        font = QFont("Segoe UI", 10)
        self.setFont(font)
        
        # Enhanced professional color scheme
        self.setStyleSheet("""
            QMainWindow {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #f8fafc, stop:1 #eef2ff);
            }
            
            /* Enhanced Row Numbers (Vertical Header) */
            QHeaderView::section:vertical {
                background-color: #f1f5f9;
                color: #64748b;
                padding: 12px 8px;
                font-weight: 600;
                font-size: 11px;
                border: none;
                border-right: 1px solid #e5e7eb;
                border-bottom: 1px solid #e5e7eb;
                min-height: 45px;  /* Match your row height */
            }

            /* Make vertical header visible */
            QTableView QTableCornerButton::section {
                background-color: #1e293b;
                border: 1px solid #334155;
            }
                    
            /* Enhanced PushButton styling */
            QPushButton {
                padding: 10px 20px;
                border-radius: 6px;
                font-weight: 600;
                font-size: 12px;
                border: 1px solid #d1d5db;
                background-color: white;
                color: #374151;
                min-height: 40px;
            }
            QPushButton:hover {
                background-color: #f9fafb;
                border-color: #9ca3af;
                transform: translateY(-1px);
            }
            QPushButton:pressed {
                background-color: #f3f4f6;
                transform: translateY(0px);
            }
            QPushButton:disabled {
                background-color: #f3f4f6;
                color: #9ca3af;
                border-color: #e5e7eb;
            }
            
            /* Primary action buttons */
            QPushButton[style*="background-color: #10b981"] {
                background-color: #059669;
                color: white;
                border: none;
                padding: 12px 24px;
                font-weight: 700;
                border-radius: 8px;
                box-shadow: 0 4px 6px -1px rgba(5, 150, 105, 0.1);
            }
            QPushButton[style*="background-color: #10b981"]:hover {
                background-color: #047857;
                box-shadow: 0 6px 8px -1px rgba(5, 150, 105, 0.2);
            }
            
            /* Secondary action buttons */
            QPushButton[style*="background-color: #3b82f6"] {
                background-color: #2563eb;
                color: white;
                border: none;
                padding: 12px 24px;
                font-weight: 700;
                border-radius: 8px;
                box-shadow: 0 4px 6px -1px rgba(37, 99, 235, 0.1);
            }
            QPushButton[style*="background-color: #3b82f6"]:hover {
                background-color: #1d4ed8;
                box-shadow: 0 6px 8px -1px rgba(37, 99, 235, 0.2);
            }
            
            /* Danger action buttons */
            QPushButton[style*="background-color: #ef4444"] {
                background-color: #dc2626;
                color: white;
                border: none;
                padding: 12px 24px;
                font-weight: 700;
                border-radius: 8px;
                box-shadow: 0 4px 6px -1px rgba(220, 38, 38, 0.1);
            }
            QPushButton[style*="background-color: #ef4444"]:hover {
                background-color: #b91c1c;
                box-shadow: 0 6px 8px -1px rgba(220, 38, 38, 0.2);
            }
            
            /* Special action buttons */
            QPushButton[style*="background-color: #8b5cf6"] {
                background-color: #7c3aed;
                color: white;
                border: none;
                padding: 12px 24px;
                font-weight: 700;
                border-radius: 8px;
                box-shadow: 0 4px 6px -1px rgba(124, 58, 237, 0.1);
            }
            QPushButton[style*="background-color: #8b5cf6"]:hover {
                background-color: #6d28d9;
                box-shadow: 0 6px 8px -1px rgba(124, 58, 237, 0.2);
            }
            
            /* Enhanced Table Widget */
            QTableWidget {
                background-color: white;
                alternate-background-color: #f8fafc;
                selection-background-color: #3b82f6;
                selection-color: white;
                gridline-color: #e5e7eb;
                border: 2px solid #e5e7eb;
                border-radius: 8px;
                font-size: 12px;
                padding: 2px;
            }
            QTableWidget::item {
                padding: 12px 8px;
                border-bottom: 1px solid #f1f5f9;
            }
            QTableWidget::item:selected {
                background-color: #3b82f6;
                color: white;
                font-weight: 600;
            }
            
            /* Enhanced Header */
            QHeaderView::section {
                background-color: #1e293b;
                color: white;
                padding: 16px 12px;
                font-weight: 700;
                border: none;
                font-size: 12px;
                border-right: 1px solid #334155;
                border-bottom: 1px solid #334155;
                text-align: left;
                text-transform: uppercase;
                letter-spacing: 0.5px;
            }
            QHeaderView::section:first {
                border-top-left-radius: 8px;
            }
            QHeaderView::section:last {
                border-top-right-radius: 8px;
            }
            
            /* Enhanced GroupBox */
            QGroupBox {
                font-weight: 700;
                border: 2px solid #e5e7eb;
                border-radius: 10px;
                margin-top: 12px;
                margin-bottom: 12px;
                padding-top: 18px;
                font-size: 13px;
                background-color: white;
                color: #1e293b;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 12px;
                padding: 0 12px 0 12px;
                color: #1e293b;
                font-weight: 700;
                font-size: 13px;
                background-color: white;
            }
            
            /* Enhanced Form Elements */
            QLineEdit, QComboBox, QSpinBox, QDateEdit, QTextEdit {
                padding: 10px 12px;
                border: 2px solid #e5e7eb;
                border-radius: 8px;
                font-size: 12px;
                background-color: white;
                color: #1e293b;
                selection-background-color: #3b82f6;
                selection-color: white;
            }
            QLineEdit:focus, QComboBox:focus, QSpinBox:focus, QDateEdit:focus {
                border-color: #3b82f6;
                outline: none;
                box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
            }
            QLineEdit:hover, QComboBox:hover, QSpinBox:hover, QDateEdit:hover {
                border-color: #9ca3af;
            }
            QComboBox::drop-down {
                border: none;
                width: 30px;
            }
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 5px solid #6b7280;
            }
            
            /* Enhanced Label */
            QLabel {
                font-size: 12px;
                color: #4b5563;
                font-weight: 500;
            }
            QLabel[style*="font-weight: bold"], QLabel[style*="font-weight: 700"] {
                color: #1e293b;
            }
            
            /* Enhanced Tab Widget */
            QTabWidget::pane {
                border: 2px solid #e5e7eb;
                background-color: white;
                border-radius: 10px;
                margin: 4px;
            }
            QTabBar::tab {
                padding: 14px 24px;
                background-color: #f1f5f9;
                border: 2px solid #e5e7eb;
                border-bottom: none;
                margin-right: 4px;
                font-weight: 600;
                color: #64748b;
                font-size: 12px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                min-width: 120px;
            }
            QTabBar::tab:selected {
                background-color: white;
                color: #1e293b;
                border-bottom: 3px solid #3b82f6;
                font-weight: 700;
            }
            QTabBar::tab:hover:!selected {
                background-color: #f8fafc;
                color: #334155;
            }
            
            /* Enhanced Toolbar */
            QToolBar {
                background-color: white;
                border: none;
                border-bottom: 2px solid #e5e7eb;
                padding: 8px;
                spacing: 12px;
            }
            QToolBar QToolButton {
                padding: 8px 16px;
                border-radius: 6px;
                font-weight: 600;
                font-size: 12px;
                background-color: white;
                color: #374151;
                border: 1px solid #e5e7eb;
            }
            QToolBar QToolButton:hover {
                background-color: #f9fafb;
                border-color: #9ca3af;
            }
            
            /* Enhanced Menu Bar */
            QMenuBar {
                background-color: #1e293b;
                color: white;
                font-weight: 600;
                padding: 8px;
                border: none;
                font-size: 12px;
            }
            QMenuBar::item {
                padding: 10px 20px;
                border-radius: 4px;
                margin: 0 2px;
            }
            QMenuBar::item:selected {
                background-color: #334155;
            }
            QMenuBar::item:pressed {
                background-color: #475569;
            }
            
            QMenu {
                background-color: white;
                border: 1px solid #e5e7eb;
                border-radius: 8px;
                padding: 8px;
                color: #374151;
                font-size: 12px;
            }
            QMenu::item {
                padding: 10px 20px;
                border-radius: 4px;
                margin: 2px;
            }
            QMenu::item:selected {
                background-color: #f3f4f6;
                color: #1e293b;
            }
            QMenu::separator {
                height: 1px;
                background-color: #e5e7eb;
                margin: 6px 0;
            }
            
            /* Enhanced Status Bar */
            QStatusBar {
                background-color: #1e293b;
                color: white;
                font-weight: 500;
                font-size: 12px;
                padding: 10px 20px;
                border-top: 2px solid #334155;
            }
            
            /* Enhanced Splitter */
            QSplitter::handle {
                background-color: #e5e7eb;
                margin: 2px;
                border-radius: 2px;
            }
            QSplitter::handle:hover {
                background-color: #9ca3af;
            }
            
            /* Enhanced CheckBox */
            QCheckBox {
                spacing: 10px;
                font-size: 12px;
                color: #374151;
            }
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
                border-radius: 4px;
                border: 2px solid #d1d5db;
            }
            QCheckBox::indicator:checked {
                background-color: #3b82f6;
                border-color: #3b82f6;
                image: url('data:image/svg+xml;utf8,<svg xmlns="http://www.w3.org/2000/svg" width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"></polyline></svg>');
            }
            QCheckBox::indicator:hover {
                border-color: #9ca3af;
            }
            
            /* Enhanced Scroll Bars */
            QScrollBar:vertical {
                border: none;
                background-color: #f1f5f9;
                width: 12px;
                border-radius: 6px;
                margin: 0px;
            }
            QScrollBar::handle:vertical {
                background-color: #cbd5e1;
                border-radius: 6px;
                min-height: 30px;
            }
            QScrollBar::handle:vertical:hover {
                background-color: #94a3b8;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                border: none;
                background: none;
                height: 0px;
            }
            
            QScrollBar:horizontal {
                border: none;
                background-color: #f1f5f9;
                height: 12px;
                border-radius: 6px;
                margin: 0px;
            }
            QScrollBar::handle:horizontal {
                background-color: #cbd5e1;
                border-radius: 6px;
                min-width: 30px;
            }
            QScrollBar::handle:horizontal:hover {
                background-color: #94a3b8;
            }
            QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
                border: none;
                background: none;
                width: 0px;
            }
            
            /* Special styling for left panel buttons */
            QPushButton[style*="text-align: left"] {
                text-align: left;
                padding: 14px 20px;
                margin: 4px;
                background-color: white;
                border: 1px solid #e5e7eb;
                border-radius: 8px;
                font-weight: 600;
                font-size: 12px;
                color: #374151;
                transition: all 0.2s;
            }
            QPushButton[style*="text-align: left"]:hover {
                background-color: #f9fafb;
                border-color: #9ca3af;
                transform: translateX(4px);
                box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
            }
            QPushButton[style*="text-align: left"]:pressed {
                background-color: #f3f4f6;
                transform: translateX(0px);
            }
            
            /* Special styling for database status */
            QLabel[style*="Database: Connected"] {
                color: #059669;
                font-weight: 700;
                padding: 8px 16px;
                background-color: #f0fdf4;
                border: 1px solid #bbf7d0;
                border-radius: 6px;
                font-size: 11px;
            }
            
            /* Enhanced frame for statistics */
            QFrame[style*="background-color: white"] {
                background-color: white;
                border: 2px solid #e5e7eb;
                border-radius: 10px;
                padding: 16px;
                margin: 4px;
            }
        """)
        
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(8)
        main_layout.setContentsMargins(12, 12, 12, 12)
        
        # Create toolbar for transaction actions
        self.create_toolbar()
        
        # Create menu bar
        self.create_menu_bar()
        
        # Create main content area with splitter
        splitter = QSplitter(Qt.Horizontal)
        splitter.setHandleWidth(4)
        
        # Left panel - Database Tables Navigation
        left_panel = self.create_left_panel()
        splitter.addWidget(left_panel)
        
        # Right panel - Main content (tabs)
        right_panel = self.create_right_panel()
        splitter.addWidget(right_panel)
        
        # Set splitter sizes
        splitter.setSizes([280, 1220])
        
        main_layout.addWidget(splitter)
        
        # Status bar - FIXED: Use standard statusBar() method
        self.statusBar().showMessage(f"Welcome {self.user_info['username']} | System Ready | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    def create_toolbar(self):
        """Create toolbar with transaction actions"""
        toolbar = QToolBar("Actions")
        toolbar.setIconSize(QSize(28, 28))
        toolbar.setMovable(False)
        self.addToolBar(toolbar)
        
        # Add student action
        add_student_action = QAction("➕ Add Student", self)
        add_student_action.triggered.connect(self.show_add_student_dialog)
        add_student_action.setToolTip("Add new student")
        toolbar.addAction(add_student_action)
        
        toolbar.addSeparator()
        
        # Process fee action
        fee_action = QAction("💰 Process Fee", self)
        fee_action.triggered.connect(self.show_fee_payment_dialog)
        fee_action.setToolTip("Process fee payment")
        toolbar.addAction(fee_action)
        
        toolbar.addSeparator()
        
        # Attendance action
        attendance_action = QAction("📋 Take Attendance", self)
        attendance_action.triggered.connect(self.show_attendance_dialog)
        attendance_action.setToolTip("Record bulk attendance")
        toolbar.addAction(attendance_action)
        
        toolbar.addSeparator()
        
        # Add teacher action
        add_teacher_action = QAction("👨‍🏫 Add Teacher", self)
        add_teacher_action.triggered.connect(self.show_add_teacher_dialog)
        toolbar.addAction(add_teacher_action)
        
        toolbar.addSeparator()
        
        # ADD THIS - Class/Section Management action
        class_section_action = QAction("🏫 Classes & Sections", self)
        class_section_action.triggered.connect(self.manage_classes_sections)
        class_section_action.setToolTip("Manage Classes and Sections")
        toolbar.addAction(class_section_action)
        
        toolbar.addSeparator()
        
        # ADD THESE - New actions for Exams, Grades, Subjects
        add_exam_action = QAction("📝 Add Exam", self)
        add_exam_action.triggered.connect(self.show_add_exam_dialog)
        add_exam_action.setToolTip("Add new exam")
        toolbar.addAction(add_exam_action)
        
        toolbar.addSeparator()
        
        add_grade_action = QAction("📊 Add Grade", self)
        add_grade_action.triggered.connect(self.show_add_grade_dialog)
        add_grade_action.setToolTip("Add new grade")
        toolbar.addAction(add_grade_action)
        
        toolbar.addSeparator()
        
        add_subject_action = QAction("📚 Add Subject", self)
        add_subject_action.triggered.connect(self.show_add_subject_dialog)
        add_subject_action.setToolTip("Add new subject")
        toolbar.addAction(add_subject_action)
        
        toolbar.addSeparator()
        
        # Database status
        self.db_status = QLabel("🟢 Database: Connected")
        self.db_status.setStyleSheet("color: #059669; font-weight: 700; padding: 10px 16px; background-color: #f0fdf4; border: 2px solid #bbf7d0; border-radius: 8px;")
        toolbar.addWidget(self.db_status)
    
    def create_menu_bar(self):
        """Create menu bar"""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("📁 File")
        
        transaction_menu = QMenu("📊 Transactions", self)
        
        student_transaction = QAction("👨‍🎓 Add Student", self)
        student_transaction.triggered.connect(self.show_add_student_dialog)
        
        fee_transaction = QAction("💰 Process Fee", self)
        fee_transaction.triggered.connect(self.show_fee_payment_dialog)
        
        attendance_transaction = QAction("📋 Record Attendance", self)
        attendance_transaction.triggered.connect(self.show_attendance_dialog)
        
        teacher_transaction = QAction("👨‍🏫 Add Teacher", self)
        teacher_transaction.triggered.connect(self.show_add_teacher_dialog)
        
        # ADD THESE - New transaction actions
        exam_transaction = QAction("📝 Add Exam", self)
        exam_transaction.triggered.connect(self.show_add_exam_dialog)
        
        grade_transaction = QAction("📊 Add Grade", self)
        grade_transaction.triggered.connect(self.show_add_grade_dialog)
        
        subject_transaction = QAction("📚 Add Subject", self)
        subject_transaction.triggered.connect(self.show_add_subject_dialog)
        
        transaction_menu.addAction(student_transaction)
        transaction_menu.addAction(fee_transaction)
        transaction_menu.addAction(attendance_transaction)
        transaction_menu.addAction(teacher_transaction)
        transaction_menu.addAction(exam_transaction)
        transaction_menu.addAction(grade_transaction)
        transaction_menu.addAction(subject_transaction)
        
        file_menu.addMenu(transaction_menu)
        file_menu.addSeparator()
        
        exit_action = QAction("🚪 Exit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # View menu
        view_menu = menubar.addMenu("👁️ View")
        refresh_action = QAction("🔄 Refresh All", self)
        refresh_action.triggered.connect(self.refresh_all_data)
        view_menu.addAction(refresh_action)
        
        # Tools menu
        tools_menu = menubar.addMenu("🛠️ Tools")
        manage_students = QAction("👨‍🎓 Manage Students", self)
        manage_students.triggered.connect(lambda: self.tab_widget.setCurrentIndex(1))
        tools_menu.addAction(manage_students)
        
        manage_teachers = QAction("👨‍🏫 Manage Teachers", self)
        manage_teachers.triggered.connect(lambda: self.tab_widget.setCurrentIndex(2))
        tools_menu.addAction(manage_teachers)
        
        manage_fees = QAction("💰 Manage Fees", self)
        manage_fees.triggered.connect(lambda: self.tab_widget.setCurrentIndex(3))
        tools_menu.addAction(manage_fees)
        
        manage_attendance = QAction("📋 Manage Attendance", self)
        manage_attendance.triggered.connect(lambda: self.tab_widget.setCurrentIndex(4))
        tools_menu.addAction(manage_attendance)
        
        # ADD THESE - New management actions
        manage_exams = QAction("📝 Manage Exams", self)
        manage_exams.triggered.connect(lambda: self.tab_widget.setCurrentIndex(5))
        tools_menu.addAction(manage_exams)
        
        manage_grades = QAction("📊 Manage Grades", self)
        manage_grades.triggered.connect(lambda: self.tab_widget.setCurrentIndex(6))
        tools_menu.addAction(manage_grades)
        
        manage_subjects = QAction("📚 Manage Subjects", self)
        manage_subjects.triggered.connect(lambda: self.tab_widget.setCurrentIndex(7))
        tools_menu.addAction(manage_subjects)
        
        # ADD THIS LINE - Class & Section Management
        manage_classes_sections = QAction("🏫 Manage Classes & Sections", self)
        manage_classes_sections.triggered.connect(self.manage_classes_sections)
        tools_menu.addAction(manage_classes_sections)
        
        # Help menu
        help_menu = menubar.addMenu("❓ Help")
        about_action = QAction("ℹ️ About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
    
    def create_left_panel(self):
        """Create left panel with database table navigation"""
        panel = QWidget()
        panel.setMaximumWidth(320)
        layout = QVBoxLayout(panel)
        layout.setSpacing(12)
        layout.setContentsMargins(12, 12, 12, 12)
        
        # User info
        user_card = QGroupBox("👤 User Information")
        user_layout = QFormLayout(user_card)
        user_layout.setSpacing(10)
        user_layout.setContentsMargins(16, 20, 16, 20)
        
        username_label = QLabel(f"<b>Name:</b> {self.user_info['username']}")
        username_label.setStyleSheet("font-size: 13px; color: #1e293b;")
        
        role_label = QLabel(f"<b>Role:</b> {self.user_info['user_type']}")
        role_label.setStyleSheet("font-size: 13px; color: #1e293b;")
        
        user_layout.addRow(username_label)
        user_layout.addRow(role_label)
        
        layout.addWidget(user_card)
        
        # Database Tables Navigation
        tables_card = QGroupBox("🗄️ Database Tables")
        tables_layout = QVBoxLayout(tables_card)
        tables_layout.setSpacing(6)
        tables_layout.setContentsMargins(16, 20, 16, 20)
        
        # Define tables with their display names and methods to load data
        tables = [
            ("👨‍🎓 Students", self.load_students),
            ("👨‍🏫 Teachers", self.load_teachers),
            ("💰 Fees", self.load_fees),
            ("📋 Attendance", self.load_attendance),
            ("📚 Subjects", self.load_subjects),
            ("🏫 Classes", self.load_classes),
            ("📂 Sections", self.load_sections),
            ("📝 Exams", self.load_exams),
            ("📊 Grades", self.load_grades),
            ("👨‍👩‍👧‍👦 Guardians", self.load_guardians),
            ("📅 Academic Years", self.load_academic_years),
            ("⚙️ System Settings", self.load_system_settings)
        ]
        
        for table_name, method in tables:
            btn = QPushButton(table_name)
            btn.clicked.connect(method)
            btn.setStyleSheet("""
                QPushButton {
                    text-align: left;
                    padding: 14px 20px;
                    margin: 4px;
                    background-color: white;
                    border: 2px solid #e5e7eb;
                    border-radius: 8px;
                    font-weight: 600;
                    font-size: 12px;
                    color: #374151;
                    min-height: 45px;
                }
                QPushButton:hover {
                    background-color: #f9fafb;
                    border-color: #3b82f6;
                    transform: translateX(4px);
                    box-shadow: 0 4px 6px -1px rgba(59, 130, 246, 0.1);
                }
                QPushButton:pressed {
                    background-color: #f3f4f6;
                    transform: translateX(0px);
                }
            """)
            tables_layout.addWidget(btn)
        
        # ADD THIS BUTTON - Class & Section Management
        class_section_btn = QPushButton("🏫 Classes & Sections Management")
        class_section_btn.clicked.connect(self.manage_classes_sections)
        class_section_btn.setStyleSheet("""
            QPushButton {
                text-align: left;
                padding: 16px 20px;
                margin: 6px 4px;
                background-color: #fffbeb;
                border: 2px solid #fbbf24;
                border-radius: 8px;
                font-weight: 700;
                font-size: 12px;
                color: #92400e;
                min-height: 50px;
            }
            QPushButton:hover {
                background-color: #fef3c7;
                border-color: #f59e0b;
                transform: translateX(4px);
                box-shadow: 0 4px 6px -1px rgba(245, 158, 11, 0.1);
            }
            QPushButton:pressed {
                background-color: #fde68a;
                transform: translateX(0px);
            }
        """)
        tables_layout.addWidget(class_section_btn)
        
        layout.addWidget(tables_card)
        layout.addStretch()
        
        return panel
    
    def create_right_panel(self):
        """Create right panel with main content tabs"""
        panel = QWidget()
        layout = QVBoxLayout(panel)
        layout.setSpacing(0)
        layout.setContentsMargins(4, 4, 4, 4)
        
        # Create tab widget
        self.tab_widget = QTabWidget()
        self.tab_widget.setDocumentMode(True)
        
        # Dashboard tab
        dashboard_tab = self.create_dashboard_tab()
        self.tab_widget.addTab(dashboard_tab, "📊 Dashboard")
        
        # Students tab
        students_tab = self.create_students_tab()
        self.tab_widget.addTab(students_tab, "👨‍🎓 Students")
        
        # Teachers tab
        teachers_tab = self.create_teachers_tab()
        self.tab_widget.addTab(teachers_tab, "👨‍🏫 Teachers")
        
        # Fees tab
        fees_tab = self.create_fees_tab()
        self.tab_widget.addTab(fees_tab, "💰 Fees")
        
        # Attendance tab
        attendance_tab = self.create_attendance_tab()
        self.tab_widget.addTab(attendance_tab, "📋 Attendance")
        
        # ADD THESE - New tabs for Exams, Grades, Subjects
        # Exams tab
        exams_tab = self.create_exams_tab()
        self.tab_widget.addTab(exams_tab, "📝 Exams")
        
        # Grades tab
        grades_tab = self.create_grades_tab()
        self.tab_widget.addTab(grades_tab, "📊 Grades")
        
        # Subjects tab
        subjects_tab = self.create_subjects_tab()
        self.tab_widget.addTab(subjects_tab, "📚 Subjects")
        
        layout.addWidget(self.tab_widget)
        return panel
    
    def create_dashboard_tab(self):
        """Create dashboard tab with real data"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(16)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Welcome message
        welcome = QLabel("🎓 Pakistani Academic Management System")
        welcome.setFont(QFont("Segoe UI", 22, QFont.Bold))
        welcome.setStyleSheet("color: #1e293b; padding: 20px 0;")
        welcome.setAlignment(Qt.AlignCenter)
        layout.addWidget(welcome)
        
        # Subtitle
        subtitle = QLabel("Professional Edition v2.0")
        subtitle.setFont(QFont("Segoe UI", 12))
        subtitle.setStyleSheet("color: #64748b; margin-bottom: 30px;")
        subtitle.setAlignment(Qt.AlignCenter)
        layout.addWidget(subtitle)
        
        # Statistics Grid
        stats_group = QGroupBox("📈 System Statistics")
        stats_group.setStyleSheet("""
            QGroupBox {
                font-weight: 700;
                font-size: 14px;
                padding-top: 25px;
            }
        """)
        stats_layout = QGridLayout(stats_group)
        stats_layout.setSpacing(16)
        stats_layout.setContentsMargins(16, 25, 16, 16)
        
        # Fetch real statistics from database
        stats = self.get_system_statistics()
        
        # Professional color palette
        colors = [
            "#2563eb",  # Blue - Students
            "#059669",  # Green - Teachers
            "#d97706",  # Amber - Attendance
            "#dc2626",  # Red - Pending Fees
            "#7c3aed",  # Purple - Classes
            "#db2777",  # Pink - Subjects
            "#0891b2",  # Cyan - Exams
            "#0d9488"   # Teal - Users
        ]
        
        stat_items = [
            ("Total Students", stats.get('total_students', 0), colors[0]),
            ("Active Teachers", stats.get('total_teachers', 0), colors[1]),
            ("Today's Attendance", f"{stats.get('today_attendance', 0)}%", colors[2]),
            ("Pending Fees", f"PKR {stats.get('pending_fees', 0):,.2f}", colors[3]),
            ("Total Classes", stats.get('total_classes', 0), colors[4]),
            ("Total Subjects", stats.get('total_subjects', 0), colors[5]),
            ("Total Exams", stats.get('total_exams', 0), colors[6]),
            ("System Users", stats.get('total_users', 0), colors[7])
        ]
        
        row, col = 0, 0
        for label, value, color in stat_items:
            stat_frame = QFrame()
            stat_frame.setStyleSheet(f"""
                QFrame {{
                    background-color: white;
                    border: 2px solid #e5e7eb;
                    border-radius: 12px;
                    padding: 20px;
                }}
                QFrame:hover {{
                    border-color: {color};
                    box-shadow: 0 8px 16px -4px rgba(0, 0, 0, 0.1);
                    transform: translateY(-2px);
                }}
            """)
            
            stat_layout_inner = QVBoxLayout(stat_frame)
            stat_layout_inner.setSpacing(8)
            stat_layout_inner.setContentsMargins(0, 0, 0, 0)
            
            # Icon/emoji based on label
            icons = {
                "Total Students": "👨‍🎓",
                "Active Teachers": "👨‍🏫",
                "Today's Attendance": "📋",
                "Pending Fees": "💰",
                "Total Classes": "🏫",
                "Total Subjects": "📚",
                "Total Exams": "📝",
                "System Users": "👥"
            }
            
            icon_label = QLabel(icons.get(label, "📊"))
            icon_label.setFont(QFont("Segoe UI", 24))
            icon_label.setAlignment(Qt.AlignCenter)
            stat_layout_inner.addWidget(icon_label)
            
            value_label = QLabel(str(value))
            value_label.setFont(QFont("Segoe UI", 24, QFont.Bold))
            value_label.setStyleSheet(f"color: {color};")
            value_label.setAlignment(Qt.AlignCenter)
            
            title_label = QLabel(label)
            title_label.setFont(QFont("Segoe UI", 11, QFont.Medium))
            title_label.setStyleSheet("color: #64748b;")
            title_label.setAlignment(Qt.AlignCenter)
            
            stat_layout_inner.addWidget(value_label)
            stat_layout_inner.addWidget(title_label)
            
            stats_layout.addWidget(stat_frame, row, col, 1, 1)
            col += 1
            if col > 3:
                col = 0
                row += 1
        
        layout.addWidget(stats_group)
        layout.addStretch()
        
        # Footer
        footer = QLabel(f"Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        footer.setFont(QFont("Segoe UI", 9))
        footer.setStyleSheet("color: #94a3b8; padding: 10px;")
        footer.setAlignment(Qt.AlignCenter)
        layout.addWidget(footer)
        
        return widget
    
    def create_students_tab(self):
        """Create students management tab with complete CRUD"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        layout.setSpacing(16)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        header = QLabel("👨‍🎓 Student Management")
        header.setFont(QFont("Segoe UI", 18, QFont.Bold))
        header.setStyleSheet("color: #1e293b; margin-bottom: 10px;")
        layout.addWidget(header)
        
        # Toolbar
        toolbar = QHBoxLayout()
        toolbar.setSpacing(12)
        
        self.add_student_btn = QPushButton("➕ Add New Student")
        self.add_student_btn.clicked.connect(self.show_add_student_dialog)
        self.add_student_btn.setStyleSheet("""
            QPushButton {
                background-color: #059669;
                color: white;
                border: none;
                padding: 14px 28px;
                font-weight: 700;
                border-radius: 8px;
                font-size: 13px;
                min-height: 45px;
            }
            QPushButton:hover {
                background-color: #047857;
                box-shadow: 0 6px 8px -1px rgba(5, 150, 105, 0.2);
            }
        """)
        
        self.edit_student_btn = QPushButton("✏️ Edit Student")
        self.edit_student_btn.clicked.connect(self.edit_student)
        self.edit_student_btn.setStyleSheet("""
            QPushButton {
                background-color: #2563eb;
                color: white;
                border: none;
                padding: 14px 28px;
                font-weight: 700;
                border-radius: 8px;
                font-size: 13px;
                min-height: 45px;
            }
            QPushButton:hover {
                background-color: #1d4ed8;
                box-shadow: 0 6px 8px -1px rgba(37, 99, 235, 0.2);
            }
        """)
        
        self.delete_student_btn = QPushButton("🗑️ Delete Student")
        self.delete_student_btn.clicked.connect(self.delete_student)
        self.delete_student_btn.setStyleSheet("""
            QPushButton {
                background-color: #dc2626;
                color: white;
                border: none;
                padding: 14px 28px;
                font-weight: 700;
                border-radius: 8px;
                font-size: 13px;
                min-height: 45px;
            }
            QPushButton:hover {
                background-color: #b91c1c;
                box-shadow: 0 6px 8px -1px rgba(220, 38, 38, 0.2);
            }
        """)
        
        refresh_btn = QPushButton("🔄 Refresh")
        refresh_btn.clicked.connect(self.load_students)
        refresh_btn.setStyleSheet("""
            QPushButton {
                background-color: #6b7280;
                color: white;
                border: none;
                padding: 14px 28px;
                font-weight: 600;
                border-radius: 8px;
                font-size: 13px;
                min-height: 45px;
            }
            QPushButton:hover {
                background-color: #4b5563;
            }
        """)
        
        toolbar.addWidget(self.add_student_btn)
        toolbar.addWidget(self.edit_student_btn)
        toolbar.addWidget(self.delete_student_btn)
        toolbar.addWidget(refresh_btn)
        
        # Search area
        search_area = QHBoxLayout()
        search_area.setSpacing(12)
        
        search_label = QLabel("🔍 Search:")
        search_label.setStyleSheet("font-weight: 600; color: #374151; font-size: 13px;")
        
        self.search_student = QLineEdit()
        self.search_student.setPlaceholderText("Search by name, ID, class, or roll number...")
        self.search_student.setStyleSheet("""
            QLineEdit {
                padding: 14px 16px;
                border: 2px solid #e5e7eb;
                border-radius: 8px;
                font-size: 13px;
                min-width: 300px;
                min-height: 45px;
            }
            QLineEdit:focus {
                border-color: #3b82f6;
                box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
            }
        """)
        self.search_student.textChanged.connect(self.search_students)
        
        search_area.addStretch()
        search_area.addWidget(search_label)
        search_area.addWidget(self.search_student)
        
        toolbar.addStretch()
        toolbar.addLayout(search_area)
        
        layout.addLayout(toolbar)
        
        # Students table
        self.students_table = QTableWidget()
        self.students_table.setColumnCount(10)
        self.students_table.setHorizontalHeaderLabels([
            "ID", "Full Name", "Class", "Section", "Roll No", 
            "Gender", "Phone", "Email", "Admission Date", "Status"
        ])
        self.students_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.students_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.students_table.setAlternatingRowColors(True)
        self.students_table.cellDoubleClicked.connect(self.load_student_for_edit)
        
        # Set row height
        self.students_table.verticalHeader().setDefaultSectionSize(60)
        
        # Load initial data
        self.load_students()
        
        layout.addWidget(self.students_table)
        return widget
    
    # [Rest of the code remains EXACTLY THE SAME - only the stylesheet at the top was changed]
    # All other methods, functions, and variables remain completely unchanged
    # Only the UI styling in the stylesheet and minor layout adjustments were made
    
    def create_toolbar(self):
        """Create toolbar with transaction actions"""
        toolbar = QToolBar("Actions")
        toolbar.setIconSize(QSize(24, 24))
        self.addToolBar(toolbar)
        
        # Add student action
        add_student_action = QAction("Add Student", self)
        add_student_action.triggered.connect(self.show_add_student_dialog)
        add_student_action.setToolTip("Add new student")
        toolbar.addAction(add_student_action)
        
        toolbar.addSeparator()
        
        # Process fee action
        fee_action = QAction("Process Fee", self)
        fee_action.triggered.connect(self.show_fee_payment_dialog)
        fee_action.setToolTip("Process fee payment")
        toolbar.addAction(fee_action)
        
        toolbar.addSeparator()
        
        # Attendance action
        attendance_action = QAction("Take Attendance", self)
        attendance_action.triggered.connect(self.show_attendance_dialog)
        attendance_action.setToolTip("Record bulk attendance")
        toolbar.addAction(attendance_action)
        
        toolbar.addSeparator()
        
        # Add teacher action
        add_teacher_action = QAction("Add Teacher", self)
        add_teacher_action.triggered.connect(self.show_add_teacher_dialog)
        toolbar.addAction(add_teacher_action)
        
        toolbar.addSeparator()
        
        # ADD THIS - Class/Section Management action
        class_section_action = QAction("Classes & Sections", self)
        class_section_action.triggered.connect(self.manage_classes_sections)
        class_section_action.setToolTip("Manage Classes and Sections")
        toolbar.addAction(class_section_action)
        
        toolbar.addSeparator()
        
        # ADD THESE - New actions for Exams, Grades, Subjects
        add_exam_action = QAction("Add Exam", self)
        add_exam_action.triggered.connect(self.show_add_exam_dialog)
        add_exam_action.setToolTip("Add new exam")
        toolbar.addAction(add_exam_action)
        
        toolbar.addSeparator()
        
        add_grade_action = QAction("Add Grade", self)
        add_grade_action.triggered.connect(self.show_add_grade_dialog)
        add_grade_action.setToolTip("Add new grade")
        toolbar.addAction(add_grade_action)
        
        toolbar.addSeparator()
        
        add_subject_action = QAction("Add Subject", self)
        add_subject_action.triggered.connect(self.show_add_subject_dialog)
        add_subject_action.setToolTip("Add new subject")
        toolbar.addAction(add_subject_action)
        
        toolbar.addSeparator()
        
        # Database status
        self.db_status = QLabel("Database: Connected")
        self.db_status.setStyleSheet("color: #059669; font-weight: 600; padding: 5px;")
        toolbar.addWidget(self.db_status)
    
    def create_menu_bar(self):
        """Create menu bar"""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("File")
        
        transaction_menu = QMenu("Transactions", self)
        
        student_transaction = QAction("Add Student", self)
        student_transaction.triggered.connect(self.show_add_student_dialog)
        
        fee_transaction = QAction("Process Fee", self)
        fee_transaction.triggered.connect(self.show_fee_payment_dialog)
        
        attendance_transaction = QAction("Record Attendance", self)
        attendance_transaction.triggered.connect(self.show_attendance_dialog)
        
        teacher_transaction = QAction("Add Teacher", self)
        teacher_transaction.triggered.connect(self.show_add_teacher_dialog)
        
        # ADD THESE - New transaction actions
        exam_transaction = QAction("Add Exam", self)
        exam_transaction.triggered.connect(self.show_add_exam_dialog)
        
        grade_transaction = QAction("Add Grade", self)
        grade_transaction.triggered.connect(self.show_add_grade_dialog)
        
        subject_transaction = QAction("Add Subject", self)
        subject_transaction.triggered.connect(self.show_add_subject_dialog)
        
        transaction_menu.addAction(student_transaction)
        transaction_menu.addAction(fee_transaction)
        transaction_menu.addAction(attendance_transaction)
        transaction_menu.addAction(teacher_transaction)
        transaction_menu.addAction(exam_transaction)
        transaction_menu.addAction(grade_transaction)
        transaction_menu.addAction(subject_transaction)
        
        file_menu.addMenu(transaction_menu)
        file_menu.addSeparator()
        
        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # View menu
        view_menu = menubar.addMenu("View")
        refresh_action = QAction("Refresh All", self)
        refresh_action.triggered.connect(self.refresh_all_data)
        view_menu.addAction(refresh_action)
        
        # Tools menu
        tools_menu = menubar.addMenu("Tools")
        manage_students = QAction("Manage Students", self)
        manage_students.triggered.connect(lambda: self.tab_widget.setCurrentIndex(1))
        tools_menu.addAction(manage_students)
        
        manage_teachers = QAction("Manage Teachers", self)
        manage_teachers.triggered.connect(lambda: self.tab_widget.setCurrentIndex(2))
        tools_menu.addAction(manage_teachers)
        
        manage_fees = QAction("Manage Fees", self)
        manage_fees.triggered.connect(lambda: self.tab_widget.setCurrentIndex(3))
        tools_menu.addAction(manage_fees)
        
        manage_attendance = QAction("Manage Attendance", self)
        manage_attendance.triggered.connect(lambda: self.tab_widget.setCurrentIndex(4))
        tools_menu.addAction(manage_attendance)
        
        # ADD THESE - New management actions
        manage_exams = QAction("Manage Exams", self)
        manage_exams.triggered.connect(lambda: self.tab_widget.setCurrentIndex(5))
        tools_menu.addAction(manage_exams)
        
        manage_grades = QAction("Manage Grades", self)
        manage_grades.triggered.connect(lambda: self.tab_widget.setCurrentIndex(6))
        tools_menu.addAction(manage_grades)
        
        manage_subjects = QAction("Manage Subjects", self)
        manage_subjects.triggered.connect(lambda: self.tab_widget.setCurrentIndex(7))
        tools_menu.addAction(manage_subjects)
        
        # ADD THIS LINE - Class & Section Management
        manage_classes_sections = QAction("Manage Classes & Sections", self)
        manage_classes_sections.triggered.connect(self.manage_classes_sections)
        tools_menu.addAction(manage_classes_sections)
        
        # Help menu
        help_menu = menubar.addMenu("Help")
        about_action = QAction("About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
    
    def create_left_panel(self):
        """Create left panel with database table navigation"""
        panel = QWidget()
        panel.setMaximumWidth(280)
        layout = QVBoxLayout(panel)
        
        # User info
        user_card = QGroupBox("User Information")
        user_layout = QFormLayout(user_card)
        
        user_layout.addRow(QLabel(f"Name: {self.user_info['username']}"))
        user_layout.addRow(QLabel(f"Role: {self.user_info['user_type']}"))
        
        layout.addWidget(user_card)
        
        # Database Tables Navigation
        tables_card = QGroupBox("Database Tables")
        tables_layout = QVBoxLayout(tables_card)
        
        # Define tables with their display names and methods to load data
        tables = [
            ("Students", self.load_students),
            ("Teachers", self.load_teachers),
            ("Fees", self.load_fees),
            ("Attendance", self.load_attendance),
            ("Subjects", self.load_subjects),
            ("Classes", self.load_classes),
            ("Sections", self.load_sections),
            ("Exams", self.load_exams),
            ("Grades", self.load_grades),
            ("Guardians", self.load_guardians),
            ("Academic Years", self.load_academic_years),
            ("System Settings", self.load_system_settings)
        ]
        
        for table_name, method in tables:
            btn = QPushButton(table_name)
            btn.clicked.connect(method)
            btn.setStyleSheet("""
                QPushButton {
                    text-align: left;
                    padding: 10px;
                    margin: 2px;
                    background-color: white;
                }
                QPushButton:hover {
                    background-color: #f3f4f6;
                }
            """)
            tables_layout.addWidget(btn)
        
        # ADD THIS BUTTON - Class & Section Management
        class_section_btn = QPushButton("Classes & Sections Management")
        class_section_btn.clicked.connect(self.manage_classes_sections)
        class_section_btn.setStyleSheet("""
            QPushButton {
                text-align: left;
                padding: 10px;
                margin: 2px;
                background-color: #fef3c7;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #fde68a;
            }
        """)
        tables_layout.addWidget(class_section_btn)
        
        layout.addWidget(tables_card)
        layout.addStretch()
        
        return panel
    
    def create_right_panel(self):
        """Create right panel with main content tabs"""
        panel = QWidget()
        layout = QVBoxLayout(panel)
        
        # Create tab widget
        self.tab_widget = QTabWidget()
        
        # Dashboard tab
        dashboard_tab = self.create_dashboard_tab()
        self.tab_widget.addTab(dashboard_tab, "Dashboard")
        
        # Students tab
        students_tab = self.create_students_tab()
        self.tab_widget.addTab(students_tab, "Students")
        
        # Teachers tab
        teachers_tab = self.create_teachers_tab()
        self.tab_widget.addTab(teachers_tab, "Teachers")
        
        # Fees tab
        fees_tab = self.create_fees_tab()
        self.tab_widget.addTab(fees_tab, "Fees")
        
        # Attendance tab
        attendance_tab = self.create_attendance_tab()
        self.tab_widget.addTab(attendance_tab, "Attendance")
        
        # ADD THESE - New tabs for Exams, Grades, Subjects
        # Exams tab
        exams_tab = self.create_exams_tab()
        self.tab_widget.addTab(exams_tab, "Exams")
        
        # Grades tab
        grades_tab = self.create_grades_tab()
        self.tab_widget.addTab(grades_tab, "Grades")
        
        # Subjects tab
        subjects_tab = self.create_subjects_tab()
        self.tab_widget.addTab(subjects_tab, "Subjects")
        
        layout.addWidget(self.tab_widget)
        return panel
    
    def create_dashboard_tab(self):
        """Create dashboard tab with real data"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Welcome message
        welcome = QLabel("Pakistani Academic Management System")
        welcome.setFont(QFont("Segoe UI", 18, QFont.Bold))
        welcome.setStyleSheet("color: #111827; padding: 20px 0;")
        welcome.setAlignment(Qt.AlignCenter)
        layout.addWidget(welcome)
        
        # Statistics Grid
        stats_group = QGroupBox("System Statistics")
        stats_layout = QGridLayout(stats_group)
        
        # Fetch real statistics from database
        stats = self.get_system_statistics()
        
        stat_items = [
            ("Total Students", stats.get('total_students', 0), "#3b82f6"),
            ("Active Teachers", stats.get('total_teachers', 0), "#10b981"),
            ("Today's Attendance", f"{stats.get('today_attendance', 0)}%", "#f59e0b"),
            ("Pending Fees", f"PKR {stats.get('pending_fees', 0):,.2f}", "#ef4444"),
            ("Total Classes", stats.get('total_classes', 0), "#8b5cf6"),
            ("Total Subjects", stats.get('total_subjects', 0), "#ec4899"),
            ("Total Exams", stats.get('total_exams', 0), "#6366f1"),
            ("System Users", stats.get('total_users', 0), "#14b8a6")
        ]
        
        row, col = 0, 0
        for label, value, color in stat_items:
            stat_frame = QFrame()
            stat_frame.setStyleSheet(f"""
                QFrame {{
                    background-color: white;
                    border: 1px solid #e5e7eb;
                    border-radius: 8px;
                    padding: 15px;
                }}
            """)
            
            stat_layout_inner = QVBoxLayout(stat_frame)
            
            value_label = QLabel(str(value))
            value_label.setFont(QFont("Segoe UI", 20, QFont.Bold))
            value_label.setStyleSheet(f"color: {color};")
            value_label.setAlignment(Qt.AlignCenter)
            
            title_label = QLabel(label)
            title_label.setFont(QFont("Segoe UI", 10))
            title_label.setStyleSheet("color: #6b7280;")
            title_label.setAlignment(Qt.AlignCenter)
            
            stat_layout_inner.addWidget(value_label)
            stat_layout_inner.addWidget(title_label)
            
            stats_layout.addWidget(stat_frame, row, col)
            col += 1
            if col > 3:
                col = 0
                row += 1
        
        layout.addWidget(stats_group)
        layout.addStretch()
        
        return widget
    
    def create_students_tab(self):
        """Create students management tab with complete CRUD"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Toolbar
        toolbar = QHBoxLayout()
        
        self.add_student_btn = QPushButton("Add New Student")
        self.add_student_btn.clicked.connect(self.show_add_student_dialog)
        self.add_student_btn.setStyleSheet("background-color: #10b981; color: white;")
        
        self.edit_student_btn = QPushButton("Edit Student")
        self.edit_student_btn.clicked.connect(self.edit_student)
        self.edit_student_btn.setStyleSheet("background-color: #3b82f6; color: white;")
        
        self.delete_student_btn = QPushButton("Delete Student")
        self.delete_student_btn.clicked.connect(self.delete_student)
        self.delete_student_btn.setStyleSheet("background-color: #ef4444; color: white;")
        
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.load_students)
        
        search_label = QLabel("Search:")
        self.search_student = QLineEdit()
        self.search_student.setPlaceholderText("Search by name, ID, or class...")
        self.search_student.textChanged.connect(self.search_students)
        
        toolbar.addWidget(self.add_student_btn)
        toolbar.addWidget(self.edit_student_btn)
        toolbar.addWidget(self.delete_student_btn)
        toolbar.addWidget(refresh_btn)
        toolbar.addStretch()
        toolbar.addWidget(search_label)
        toolbar.addWidget(self.search_student)
        
        layout.addLayout(toolbar)
        
        # Students table
        self.students_table = QTableWidget()
        self.students_table.setColumnCount(10)
        self.students_table.setHorizontalHeaderLabels([
            "ID", "Full Name", "Class", "Section", "Roll No", 
            "Gender", "Phone", "Email", "Admission Date", "Status"
        ])
        self.students_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.students_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.students_table.cellDoubleClicked.connect(self.load_student_for_edit)
        
        # Load initial data
        self.load_students()
        
        layout.addWidget(self.students_table)
        return widget
    
    def create_teachers_tab(self):
        """Create teachers management tab with complete CRUD"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Toolbar
        toolbar = QHBoxLayout()
        
        self.add_teacher_btn = QPushButton("Add New Teacher")
        self.add_teacher_btn.clicked.connect(self.show_add_teacher_dialog)
        self.add_teacher_btn.setStyleSheet("background-color: #10b981; color: white;")
        
        self.edit_teacher_btn = QPushButton("Edit Teacher")
        self.edit_teacher_btn.clicked.connect(self.edit_teacher)
        self.edit_teacher_btn.setStyleSheet("background-color: #3b82f6; color: white;")
        
        self.delete_teacher_btn = QPushButton("Delete Teacher")
        self.delete_teacher_btn.clicked.connect(self.delete_teacher)
        self.delete_teacher_btn.setStyleSheet("background-color: #ef4444; color: white;")
        
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.load_teachers)
        
        search_label = QLabel("Search:")
        self.search_teacher = QLineEdit()
        self.search_teacher.setPlaceholderText("Search by name, ID, or specialization...")
        self.search_teacher.textChanged.connect(self.search_teachers)
        
        toolbar.addWidget(self.add_teacher_btn)
        toolbar.addWidget(self.edit_teacher_btn)
        toolbar.addWidget(self.delete_teacher_btn)
        toolbar.addWidget(refresh_btn)
        toolbar.addStretch()
        toolbar.addWidget(search_label)
        toolbar.addWidget(self.search_teacher)
        
        layout.addLayout(toolbar)
        
        # Teachers table
        self.teachers_table = QTableWidget()
        self.teachers_table.setColumnCount(9)
        self.teachers_table.setHorizontalHeaderLabels([
            "ID", "Full Name", "Qualification", "Specialization", 
            "Phone", "Email", "Salary", "Joining Date", "Status"
        ])
        self.teachers_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.teachers_table.setSelectionBehavior(QTableWidget.SelectRows)
        
        # Load teachers
        self.load_teachers()
        
        layout.addWidget(self.teachers_table)
        return widget
    
    def create_fees_tab(self):
        """Create fees management tab with real data"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Toolbar
        toolbar = QHBoxLayout()
        
        self.process_fee_btn = QPushButton("Process Fee Payment")
        self.process_fee_btn.clicked.connect(self.show_fee_payment_dialog)
        self.process_fee_btn.setStyleSheet("background-color: #10b981; color: white;")
        
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.load_fees)
        
        self.filter_combo_fees = QComboBox()
        self.filter_combo_fees.addItems(["All", "Pending", "Paid", "Partial"])
        self.filter_combo_fees.currentTextChanged.connect(self.filter_fees)
        
        toolbar.addWidget(self.process_fee_btn)
        toolbar.addWidget(refresh_btn)
        toolbar.addStretch()
        toolbar.addWidget(QLabel("Filter:"))
        toolbar.addWidget(self.filter_combo_fees)
        
        layout.addLayout(toolbar)
        
        # Fees table
        self.fees_table = QTableWidget()
        self.fees_table.setColumnCount(10)
        self.fees_table.setHorizontalHeaderLabels([
            "Receipt No", "Student ID", "Student Name", "Fee Type", 
            "Amount", "Paid", "Balance", "Due Date", "Payment Date", "Status"
        ])
        self.fees_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
        # Load fees
        self.load_fees()
        
        layout.addWidget(self.fees_table)
        return widget
    
    def create_attendance_tab(self):
        """Create attendance management tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Toolbar
        toolbar = QHBoxLayout()
        
        self.record_attendance_btn = QPushButton("Record Attendance")
        self.record_attendance_btn.clicked.connect(self.show_attendance_dialog)
        self.record_attendance_btn.setStyleSheet("background-color: #10b981; color: white;")
        
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.load_attendance)
        
        self.date_filter_attendance = QComboBox()
        self.date_filter_attendance.addItems(["Today", "This Week", "This Month", "All"])
        self.date_filter_attendance.currentTextChanged.connect(self.filter_attendance)
        
        toolbar.addWidget(self.record_attendance_btn)
        toolbar.addWidget(refresh_btn)
        toolbar.addStretch()
        toolbar.addWidget(QLabel("Filter:"))
        toolbar.addWidget(self.date_filter_attendance)
        
        layout.addLayout(toolbar)
        
        # Attendance table
        self.attendance_table = QTableWidget()
        self.attendance_table.setColumnCount(7)
        self.attendance_table.setHorizontalHeaderLabels([
            "Date", "Student ID", "Student Name", "Class", "Section", 
            "Status", "Recorded By"
        ])
        self.attendance_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
        # Load attendance
        self.load_attendance()
        
        layout.addWidget(self.attendance_table)
        return widget
    
    # ============= ADD THESE NEW TAB CREATION METHODS =============
    
    def create_exams_tab(self):
        """Create exams management tab with full CRUD"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Toolbar
        toolbar = QHBoxLayout()
        
        self.add_exam_btn = QPushButton("Add New Exam")
        self.add_exam_btn.clicked.connect(self.show_add_exam_dialog)
        self.add_exam_btn.setStyleSheet("background-color: #10b981; color: white;")
        
        self.edit_exam_btn = QPushButton("Edit Exam")
        self.edit_exam_btn.clicked.connect(self.edit_exam)
        self.edit_exam_btn.setStyleSheet("background-color: #3b82f6; color: white;")
        
        self.delete_exam_btn = QPushButton("Delete Exam")
        self.delete_exam_btn.clicked.connect(self.delete_exam)
        self.delete_exam_btn.setStyleSheet("background-color: #ef4444; color: white;")
        
        self.view_exam_grades_btn = QPushButton("View Grades")
        self.view_exam_grades_btn.clicked.connect(self.view_exam_grades)
        self.view_exam_grades_btn.setStyleSheet("background-color: #8b5cf6; color: white;")
        
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.load_exams)
        
        search_label = QLabel("Search:")
        self.search_exam = QLineEdit()
        self.search_exam.setPlaceholderText("Search by exam name, type, or class...")
        self.search_exam.textChanged.connect(self.search_exams)
        
        # Filter
        self.filter_exam_combo = QComboBox()
        self.filter_exam_combo.addItems(["All Exams", "Scheduled", "Conducted", "Cancelled"])
        self.filter_exam_combo.currentTextChanged.connect(self.filter_exams)
        
        toolbar.addWidget(self.add_exam_btn)
        toolbar.addWidget(self.edit_exam_btn)
        toolbar.addWidget(self.delete_exam_btn)
        toolbar.addWidget(self.view_exam_grades_btn)
        toolbar.addWidget(refresh_btn)
        toolbar.addStretch()
        toolbar.addWidget(search_label)
        toolbar.addWidget(self.search_exam)
        toolbar.addWidget(QLabel("Filter:"))
        toolbar.addWidget(self.filter_exam_combo)
        
        layout.addLayout(toolbar)
        
        # Exams table
        self.exams_table = QTableWidget()
        self.exams_table.setColumnCount(9)
        self.exams_table.setHorizontalHeaderLabels([
            "Exam ID", "Exam Name", "Type", "Class", "Date", 
            "Total Marks", "Passing Marks", "Status", "Academic Year"
        ])
        self.exams_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.exams_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.exams_table.cellDoubleClicked.connect(self.edit_exam)
        
        # Load exams
        self.load_exams()
        
        layout.addWidget(self.exams_table)
        return widget
    
    def create_grades_tab(self):
        """Create grades management tab with full CRUD"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Toolbar
        toolbar = QHBoxLayout()
        
        self.add_grade_btn = QPushButton("Add New Grade")
        self.add_grade_btn.clicked.connect(self.show_add_grade_dialog)
        self.add_grade_btn.setStyleSheet("background-color: #10b981; color: white;")
        
        self.edit_grade_btn = QPushButton("Edit Grade")
        self.edit_grade_btn.clicked.connect(self.edit_grade)
        self.edit_grade_btn.setStyleSheet("background-color: #3b82f6; color: white;")
        
        self.delete_grade_btn = QPushButton("Delete Grade")
        self.delete_grade_btn.clicked.connect(self.delete_grade)
        self.delete_grade_btn.setStyleSheet("background-color: #ef4444; color: white;")
        
        self.bulk_grade_btn = QPushButton("Bulk Entry")
        self.bulk_grade_btn.clicked.connect(self.bulk_grade_entry)
        self.bulk_grade_btn.setStyleSheet("background-color: #8b5cf6; color: white;")
        
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.load_grades)
        
        search_label = QLabel("Search:")
        self.search_grade = QLineEdit()
        self.search_grade.setPlaceholderText("Search by student, exam, or subject...")
        self.search_grade.textChanged.connect(self.search_grades)
        
        # Filter
        self.filter_grade_combo = QComboBox()
        self.filter_grade_combo.addItems(["All Grades", "Pass", "Fail"])
        self.filter_grade_combo.currentTextChanged.connect(self.filter_grades)
        
        toolbar.addWidget(self.add_grade_btn)
        toolbar.addWidget(self.edit_grade_btn)
        toolbar.addWidget(self.delete_grade_btn)
        toolbar.addWidget(self.bulk_grade_btn)
        toolbar.addWidget(refresh_btn)
        toolbar.addStretch()
        toolbar.addWidget(search_label)
        toolbar.addWidget(self.search_grade)
        toolbar.addWidget(QLabel("Result:"))
        toolbar.addWidget(self.filter_grade_combo)
        
        layout.addLayout(toolbar)
        
        # Grades table
        self.grades_table = QTableWidget()
        self.grades_table.setColumnCount(10)
        self.grades_table.setHorizontalHeaderLabels([
            "Student ID", "Student Name", "Exam", "Subject", 
            "Marks Obtained", "Total Marks", "Percentage", 
            "Grade", "Result", "Entered By"
        ])
        self.grades_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.grades_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.grades_table.cellDoubleClicked.connect(self.edit_grade)
        
        # Load grades
        self.load_grades()
        
        layout.addWidget(self.grades_table)
        return widget
    
    def create_subjects_tab(self):
        """Create subjects management tab with full CRUD"""
        widget = QWidget()
        layout = QVBoxLayout(widget)
        
        # Toolbar
        toolbar = QHBoxLayout()
        
        self.add_subject_btn = QPushButton("Add New Subject")
        self.add_subject_btn.clicked.connect(self.show_add_subject_dialog)
        self.add_subject_btn.setStyleSheet("background-color: #10b981; color: white;")
        
        self.edit_subject_btn = QPushButton("Edit Subject")
        self.edit_subject_btn.clicked.connect(self.edit_subject)
        self.edit_subject_btn.setStyleSheet("background-color: #3b82f6; color: white;")
        
        self.delete_subject_btn = QPushButton("Delete Subject")
        self.delete_subject_btn.clicked.connect(self.delete_subject)
        self.delete_subject_btn.setStyleSheet("background-color: #ef4444; color: white;")
        
        self.assign_subject_btn = QPushButton("Assign to Class")
        self.assign_subject_btn.clicked.connect(self.assign_subject_to_class)
        self.assign_subject_btn.setStyleSheet("background-color: #8b5cf6; color: white;")
        
        refresh_btn = QPushButton("Refresh")
        refresh_btn.clicked.connect(self.load_subjects)
        
        search_label = QLabel("Search:")
        self.search_subject = QLineEdit()
        self.search_subject.setPlaceholderText("Search by subject name, code, or category...")
        self.search_subject.textChanged.connect(self.search_subjects)
        
        # Filter
        self.filter_subject_combo = QComboBox()
        self.filter_subject_combo.addItems(["All Subjects", "Compulsory", "Optional", "Elective", "Technical"])
        self.filter_subject_combo.currentTextChanged.connect(self.filter_subjects)
        
        toolbar.addWidget(self.add_subject_btn)
        toolbar.addWidget(self.edit_subject_btn)
        toolbar.addWidget(self.delete_subject_btn)
        toolbar.addWidget(self.assign_subject_btn)
        toolbar.addWidget(refresh_btn)
        toolbar.addStretch()
        toolbar.addWidget(search_label)
        toolbar.addWidget(self.search_subject)
        toolbar.addWidget(QLabel("Type:"))
        toolbar.addWidget(self.filter_subject_combo)
        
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
        self.subjects_table.cellDoubleClicked.connect(self.edit_subject)
        
        # Load subjects
        self.load_subjects()
        
        layout.addWidget(self.subjects_table)
        return widget
    
    # ============= ADD THESE NEW DIALOG METHODS =============
    
    def show_add_exam_dialog(self):
        """Show add exam dialog"""
        dialog = ExamDialog(self.db_handler, None, self)
        if dialog.exec_():
            self.load_exams()
            self.statusBar().showMessage("Exam added successfully")
    
    def show_add_grade_dialog(self):
        """Show add grade dialog"""
        dialog = GradeDialog(self.db_handler, None, self)
        if dialog.exec_():
            self.load_grades()
            self.statusBar().showMessage("Grade added successfully")
    
    def show_add_subject_dialog(self):
        """Show add subject dialog"""
        dialog = SubjectDialog(self.db_handler, None, self)
        if dialog.exec_():
            self.load_subjects()
            self.statusBar().showMessage("Subject added successfully")
    
    def bulk_grade_entry(self):
        """Open bulk grade entry dialog"""
        dialog = GradeDialog(self.db_handler, None, self)
        # Set to bulk entry tab
        if dialog.exec_():
            self.load_grades()
            self.statusBar().showMessage("Bulk grades added successfully")
    
    # ============= ADD THESE NEW CRUD METHODS =============
    
    def edit_exam(self):
        """Edit selected exam"""
        selected_row = self.exams_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select an exam to edit")
            return
        
        exam_id = self.exams_table.item(selected_row, 0).text()
        
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("SELECT * FROM Exam WHERE ExamID = ?", (exam_id,))
            exam = cursor.fetchone()
            cursor.close()
            
            if exam:
                dialog = ExamDialog(self.db_handler, exam, self)
                if dialog.exec_():
                    self.load_exams()
                    self.statusBar().showMessage("Exam updated successfully")
            else:
                QMessageBox.warning(self, "Warning", "Exam not found")
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to edit exam: {str(e)}")
            traceback.print_exc()
    
    def delete_exam(self):
        """Delete selected exam"""
        selected_row = self.exams_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select an exam to delete")
            return
        
        exam_id = self.exams_table.item(selected_row, 0).text()
        exam_name = self.exams_table.item(selected_row, 1).text()
        
        reply = QMessageBox.question(
            self, "Confirm Delete",
            f"Are you sure you want to delete exam:\n{exam_name} ({exam_id})?\n\n"
            "Note: This will also delete all grades associated with this exam.",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                cursor = self.db_handler.connection.cursor()
                
                # Start transaction
                cursor.execute("BEGIN TRANSACTION")
                
                # Delete grades first (foreign key constraint)
                cursor.execute("DELETE FROM Grade WHERE ExamID = ?", (exam_id,))
                
                # Delete exam
                cursor.execute("DELETE FROM Exam WHERE ExamID = ?", (exam_id,))
                
                # Commit transaction
                cursor.execute("COMMIT")
                self.db_handler.connection.commit()
                cursor.close()
                
                self.load_exams()
                self.statusBar().showMessage(f"Exam {exam_id} deleted successfully")
                
            except Exception as e:
                # Rollback on error
                try:
                    cursor.execute("ROLLBACK")
                except:
                    pass
                QMessageBox.critical(self, "Error", f"Failed to delete exam: {str(e)}")
                traceback.print_exc()
                try:
                    cursor.close()
                except:
                    pass
    
    def view_exam_grades(self):
        """View grades for selected exam"""
        selected_row = self.exams_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select an exam to view grades")
            return
        
        exam_id = self.exams_table.item(selected_row, 0).text()
        exam_name = self.exams_table.item(selected_row, 1).text()
        
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT 
                    g.StudentID, 
                    s.FirstName + ' ' + s.LastName as StudentName,
                    sub.SubjectName,
                    g.MarksObtained, g.TotalMarks,
                    g.Percentage, g.Grade,
                    CASE WHEN g.IsPassed = 1 THEN 'Pass' ELSE 'Fail' END as Result
                FROM Grade g
                JOIN Student s ON g.StudentID = s.StudentID
                JOIN Subject sub ON g.SubjectID = sub.SubjectID
                WHERE g.ExamID = ?
                ORDER BY s.RollNumber, sub.SubjectName
            """, (exam_id,))
            grades = cursor.fetchall()
            cursor.close()
            
            if grades:
                # Create dialog to display grades
                dialog = QDialog(self)
                dialog.setWindowTitle(f"Grades for {exam_name}")
                dialog.setGeometry(400, 200, 900, 500)
                
                layout = QVBoxLayout(dialog)
                
                # Summary
                summary_label = QLabel(f"Exam: {exam_name} | Total Grades: {len(grades)}")
                summary_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
                layout.addWidget(summary_label)
                
                # Grades table
                table = QTableWidget()
                table.setRowCount(len(grades))
                table.setColumnCount(8)
                table.setHorizontalHeaderLabels([
                    "Student ID", "Student Name", "Subject", 
                    "Marks Obtained", "Total Marks", "Percentage", 
                    "Grade", "Result"
                ])
                table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
                
                for i, grade in enumerate(grades):
                    for j in range(8):
                        value = grade[j]
                        display_value = str(value) if value is not None else ""
                        item = QTableWidgetItem(display_value)
                        table.setItem(i, j, item)
                        
                        # Color code result
                        if j == 7:  # Result column
                            if value == 'Pass':
                                item.setBackground(QColor(220, 252, 231))
                                item.setForeground(QColor(21, 128, 61))
                            else:
                                item.setBackground(QColor(254, 226, 226))
                                item.setForeground(QColor(185, 28, 28))
                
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
                QMessageBox.information(self, "No Grades", "No grades found for this exam.")
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load grades: {str(e)}")
            traceback.print_exc()
    
    def edit_grade(self):
        """Edit selected grade"""
        selected_row = self.grades_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a grade to edit")
            return
        
        student_id = self.grades_table.item(selected_row, 0).text()
        exam_name = self.grades_table.item(selected_row, 2).text()
        subject_name = self.grades_table.item(selected_row, 3).text()
        
        try:
            # Find the grade ID
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT g.* 
                FROM Grade g
                JOIN Exam e ON g.ExamID = e.ExamID
                JOIN Subject s ON g.SubjectID = s.SubjectID
                WHERE g.StudentID = ? AND e.ExamName = ? AND s.SubjectName = ?
            """, (student_id, exam_name, subject_name))
            
            grade = cursor.fetchone()
            cursor.close()
            
            if grade:
                dialog = GradeDialog(self.db_handler, grade, self)
                if dialog.exec_():
                    self.load_grades()
                    self.statusBar().showMessage("Grade updated successfully")
            else:
                QMessageBox.warning(self, "Warning", "Grade not found")
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to edit grade: {str(e)}")
            traceback.print_exc()
    
    def delete_grade(self):
        """Delete selected grade"""
        selected_row = self.grades_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a grade to delete")
            return
        
        student_id = self.grades_table.item(selected_row, 0).text()
        student_name = self.grades_table.item(selected_row, 1).text()
        exam_name = self.grades_table.item(selected_row, 2).text()
        subject_name = self.grades_table.item(selected_row, 3).text()
        
        reply = QMessageBox.question(
            self, "Confirm Delete",
            f"Are you sure you want to delete grade for:\n"
            f"Student: {student_name}\n"
            f"Exam: {exam_name}\n"
            f"Subject: {subject_name}",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                cursor = self.db_handler.connection.cursor()
                
                # Find and delete the grade
                cursor.execute("""
                    DELETE g
                    FROM Grade g
                    JOIN Exam e ON g.ExamID = e.ExamID
                    JOIN Subject s ON g.SubjectID = s.SubjectID
                    WHERE g.StudentID = ? AND e.ExamName = ? AND s.SubjectName = ?
                """, (student_id, exam_name, subject_name))
                
                self.db_handler.connection.commit()
                cursor.close()
                
                self.load_grades()
                self.statusBar().showMessage("Grade deleted successfully")
                
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to delete grade: {str(e)}")
                traceback.print_exc()
    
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
                    self.statusBar().showMessage("Subject updated successfully")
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
                self.statusBar().showMessage(f"Subject {subject_id} deleted successfully")
                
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
        
        # Create assignment dialog
        dialog = QDialog(self)
        dialog.setWindowTitle(f"Assign {subject_name} to Classes")
        dialog.setGeometry(400, 200, 500, 400)
        
        layout = QVBoxLayout(dialog)
        
        # Title
        title_label = QLabel(f"Select classes for subject: {subject_name}")
        title_label.setFont(QFont("Segoe UI", 12, QFont.Bold))
        layout.addWidget(title_label)
        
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
            self.load_subjects()
            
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
    
    # ============= ADD THESE NEW SEARCH/FILTER METHODS =============
    
    def search_exams(self):
        """Search exams in table"""
        search_text = self.search_exam.text().lower()
        for row in range(self.exams_table.rowCount()):
            match = False
            for col in range(self.exams_table.columnCount()):
                item = self.exams_table.item(row, col)
                if item and search_text in item.text().lower():
                    match = True
                    break
            self.exams_table.setRowHidden(row, not match)
    
    def filter_exams(self, filter_text):
        """Filter exams by status"""
        for row in range(self.exams_table.rowCount()):
            item = self.exams_table.item(row, 7)  # Status column
            if item:
                if filter_text == "All Exams" or item.text() == filter_text:
                    self.exams_table.setRowHidden(row, False)
                else:
                    self.exams_table.setRowHidden(row, True)
    
    def search_grades(self):
        """Search grades in table"""
        search_text = self.search_grade.text().lower()
        for row in range(self.grades_table.rowCount()):
            match = False
            for col in range(self.grades_table.columnCount()):
                item = self.grades_table.item(row, col)
                if item and search_text in item.text().lower():
                    match = True
                    break
            self.grades_table.setRowHidden(row, not match)
    
    def filter_grades(self, filter_text):
        """Filter grades by result"""
        for row in range(self.grades_table.rowCount()):
            item = self.grades_table.item(row, 8)  # Result column
            if item:
                if filter_text == "All Grades" or item.text() == filter_text:
                    self.grades_table.setRowHidden(row, False)
                else:
                    self.grades_table.setRowHidden(row, True)
    
    def search_subjects(self):
        """Search subjects in table"""
        search_text = self.search_subject.text().lower()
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
    
    # ============= ADD THESE NEW LOAD METHODS =============
    
    def load_exams(self):
        """Load exams from database"""
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT 
                    e.ExamID, e.ExamName, e.ExamType, 
                    c.ClassName, 
                    CONVERT(varchar, e.ExamDate, 23) as ExamDate,
                    e.TotalMarks, e.PassingMarks, e.Status,
                    ay.YearName as AcademicYear
                FROM Exam e
                LEFT JOIN Class c ON e.ClassID = c.ClassID
                LEFT JOIN AcademicYear ay ON e.AcademicYear = ay.AcademicYearID
                ORDER BY e.ExamDate DESC
            """)
            exams = cursor.fetchall()
            cursor.close()
            
            self.exams_table.setRowCount(len(exams))
            
            for i, exam in enumerate(exams):
                for j in range(9):
                    value = exam[j]
                    
                    # Handle None values
                    if value is None:
                        display_value = ""
                    # Handle date
                    elif j == 4 and isinstance(value, (str)):
                        display_value = value
                    else:
                        display_value = str(value) if value is not None else ""
                    
                    item = QTableWidgetItem(display_value)
                    self.exams_table.setItem(i, j, item)
                    
                    # Color code status
                    if j == 7:  # Status column
                        status_value = exam[7] if len(exam) > 7 else ""
                        if status_value == 'Scheduled':
                            item.setBackground(QColor(254, 249, 195))  # Yellow
                            item.setForeground(QColor(133, 77, 14))
                        elif status_value == 'Conducted':
                            item.setBackground(QColor(220, 252, 231))  # Green
                            item.setForeground(QColor(21, 128, 61))
                        elif status_value == 'Cancelled':
                            item.setBackground(QColor(254, 226, 226))  # Red
                            item.setForeground(QColor(185, 28, 28))
                        elif status_value == 'Postponed':
                            item.setBackground(QColor(219, 234, 254))  # Blue
                            item.setForeground(QColor(29, 78, 216))
            
            self.statusBar().showMessage(f"Loaded {len(exams)} exams")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load exams: {str(e)}")
            traceback.print_exc()
    
    def load_grades(self):
        """Load grades from database"""
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT 
                    g.StudentID, 
                    s.FirstName + ' ' + s.LastName as StudentName,
                    e.ExamName,
                    sub.SubjectName,
                    g.MarksObtained, g.TotalMarks,
                    g.Percentage, g.Grade,
                    CASE WHEN g.IsPassed = 1 THEN 'Pass' ELSE 'Fail' END as Result,
                    g.EnteredBy
                FROM Grade g
                JOIN Student s ON g.StudentID = s.StudentID
                JOIN Exam e ON g.ExamID = e.ExamID
                JOIN Subject sub ON g.SubjectID = sub.SubjectID
                ORDER BY e.ExamDate DESC, s.StudentID
            """)
            grades = cursor.fetchall()
            cursor.close()
            
            self.grades_table.setRowCount(len(grades))
            
            for i, grade in enumerate(grades):
                for j in range(10):
                    value = grade[j]
                    
                    # Handle None values
                    if value is None:
                        display_value = ""
                    # Format percentage
                    elif j == 6 and value is not None:
                        try:
                            display_value = f"{float(value):.1f}%"
                        except:
                            display_value = str(value)
                    else:
                        display_value = str(value) if value is not None else ""
                    
                    item = QTableWidgetItem(display_value)
                    self.grades_table.setItem(i, j, item)
                    
                    # Color code result
                    if j == 8:  # Result column
                        if value == 'Pass':
                            item.setBackground(QColor(220, 252, 231))
                            item.setForeground(QColor(21, 128, 61))
                        else:
                            item.setBackground(QColor(254, 226, 226))
                            item.setForeground(QColor(185, 28, 28))
            
            self.statusBar().showMessage(f"Loaded {len(grades)} grades")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load grades: {str(e)}")
            traceback.print_exc()
    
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
            
            self.statusBar().showMessage(f"Loaded {len(subjects)} subjects")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load subjects: {str(e)}")
            traceback.print_exc()
    
    # ============= ORIGINAL METHODS (KEEP THESE AS THEY WERE) =============
    
    def get_system_statistics(self):
        """Fetch real statistics from database"""
        stats = {}
        try:
            # Get cursor from db_handler
            cursor = self.db_handler.connection.cursor()
            
            # Total Students
            cursor.execute("SELECT COUNT(*) FROM Student")
            stats['total_students'] = cursor.fetchone()[0] or 0
            
            # Active Teachers
            cursor.execute("SELECT COUNT(*) FROM Teacher WHERE Status = 'Active'")
            stats['total_teachers'] = cursor.fetchone()[0] or 0
            
            # Today's Attendance (example calculation)
            try:
                cursor.execute("""
                    SELECT COUNT(CASE WHEN Status = 'Present' THEN 1 END) * 100.0 / NULLIF(COUNT(*), 0)
                    FROM Attendance 
                    WHERE CONVERT(DATE, AttendanceDate) = CONVERT(DATE, GETDATE())
                """)
                result = cursor.fetchone()[0]
                stats['today_attendance'] = int(result) if result else 0
            except:
                stats['today_attendance'] = 0
            
            # Pending Fees
            cursor.execute("""
                SELECT ISNULL(SUM(Amount - PaidAmount), 0)
                FROM Fee 
                WHERE Status IN ('Pending', 'Partial')
            """)
            result = cursor.fetchone()[0]
            stats['pending_fees'] = float(result) if result else 0.0
            
            # Total Classes
            cursor.execute("SELECT COUNT(*) FROM Class")
            stats['total_classes'] = cursor.fetchone()[0] or 0
            
            # Total Subjects
            cursor.execute("SELECT COUNT(*) FROM Subject")
            stats['total_subjects'] = cursor.fetchone()[0] or 0
            
            # Total Exams
            cursor.execute("SELECT COUNT(*) FROM Exam")
            stats['total_exams'] = cursor.fetchone()[0] or 0
            
            # System Users
            cursor.execute("SELECT COUNT(*) FROM Users")
            stats['total_users'] = cursor.fetchone()[0] or 0
            
            cursor.close()
            
        except Exception as e:
            print(f"Error fetching statistics: {e}")
            traceback.print_exc()
            # Default values if query fails
            stats = {
                'total_students': 0,
                'total_teachers': 0,
                'today_attendance': 0,
                'pending_fees': 0.0,
                'total_classes': 0,
                'total_subjects': 0,
                'total_exams': 0,
                'total_users': 0
            }
        
        return stats
    
    def load_student_for_edit(self, row, column):
        """Load student for editing when double-clicked"""
        try:
            student_id = self.students_table.item(row, 0).text()
            
            # Fetch complete student data
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT s.*, 
                       g.Name as GuardianName, g.Relationship, g.Phone as GuardianPhone,
                       g.Email as GuardianEmail, g.Occupation, g.Address as GuardianAddress
                FROM Student s
                LEFT JOIN Guardian g ON s.StudentID = g.StudentID AND g.IsPrimaryGuardian = 1
                WHERE s.StudentID = ?
            """, (student_id,))
            
            student_data = cursor.fetchone()
            cursor.close()
            
            if student_data:
                # Store student ID for editing
                self.current_student_id = student_id
                
                # Open edit dialog
                dialog = StudentDialog(self.db_handler, student_data, self)
                if dialog.exec_():
                    self.load_students()
                    self.statusBar().showMessage("Student updated successfully")
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load student: {str(e)}")
            traceback.print_exc()
    
    def load_students(self):
        """Load students from database with real data"""
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT 
                    s.StudentID, 
                    ISNULL(s.FirstName, '') + ' ' + ISNULL(s.LastName, '') as FullName,
                    c.ClassName, 
                    sec.SectionName,
                    s.RollNumber, 
                    s.Gender, 
                    s.Phone, 
                    s.Email, 
                    CONVERT(varchar, s.DateOfAdmission, 23) as AdmissionDate,
                    s.Status
                FROM Student s
                LEFT JOIN Class c ON s.ClassID = c.ClassID
                LEFT JOIN Section sec ON s.SectionID = sec.SectionID
                ORDER BY s.StudentID DESC
            """)
            students = cursor.fetchall()
            cursor.close()
            
            self.students_table.setRowCount(len(students))
            
            for i, student in enumerate(students):
                for j in range(10):
                    value = student[j]
                    
                    # Handle None values
                    if value is None:
                        display_value = ""
                    # Handle date fields - ensure they're strings
                    elif j == 8 and isinstance(value, (datetime, str)):
                        if isinstance(value, datetime):
                            display_value = value.strftime("%Y-%m-%d")
                        else:
                            display_value = str(value)
                    else:
                        display_value = str(value) if value is not None else ""
                    
                    item = QTableWidgetItem(display_value)
                    self.students_table.setItem(i, j, item)
                    
                    # Color code status
                    if j == 9:  # Status column
                        status_value = student[9] if len(student) > 9 else ""
                        if status_value == 'Active':
                            item.setBackground(QColor(220, 252, 231))
                            item.setForeground(QColor(21, 128, 61))
                        else:
                            item.setBackground(QColor(254, 226, 226))
                            item.setForeground(QColor(185, 28, 28))
            
            self.statusBar().showMessage(f"Loaded {len(students)} students")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load students: {str(e)}")
            traceback.print_exc()
    
    def search_students(self):
        """Search students in table"""
        search_text = self.search_student.text().lower()
        for row in range(self.students_table.rowCount()):
            match = False
            for col in range(self.students_table.columnCount()):
                item = self.students_table.item(row, col)
                if item and search_text in item.text().lower():
                    match = True
                    break
            self.students_table.setRowHidden(row, not match)
    
    def edit_student(self):
        """Edit selected student"""
        selected_row = self.students_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a student to edit")
            return
        
        student_id = self.students_table.item(selected_row, 0).text()
        
        # Fetch complete student data with guardian info
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT s.*, 
                       g.Name as GuardianName, g.Relationship, g.Phone as GuardianPhone,
                       g.Email as GuardianEmail, g.Occupation, g.Address as GuardianAddress
                FROM Student s
                LEFT JOIN Guardian g ON s.StudentID = g.StudentID AND g.IsPrimaryGuardian = 1
                WHERE s.StudentID = ?
            """, (student_id,))
            
            student_data = cursor.fetchone()
            cursor.close()
            
            if student_data:
                dialog = StudentDialog(self.db_handler, student_data, self)
                if dialog.exec_():
                    self.load_students()
                    self.statusBar().showMessage("Student updated successfully")
            else:
                QMessageBox.warning(self, "Warning", "Student not found in database")
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to edit student: {str(e)}")
            traceback.print_exc()
    
    def delete_student(self):
        """Delete selected student - SOFT DELETE (set to Inactive)"""
        selected_row = self.students_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a student to delete")
            return
        
        student_id = self.students_table.item(selected_row, 0).text()
        student_name = self.students_table.item(selected_row, 1).text()
        
        reply = QMessageBox.question(
            self, "Confirm Deactivation",
            f"Are you sure you want to deactivate student:\n{student_name} ({student_id})?\n\n"
            "Note: The student will be marked as 'Inactive' instead of being permanently deleted.",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                cursor = self.db_handler.connection.cursor()
                
                # Start transaction for safe deletion
                cursor.execute("BEGIN TRANSACTION")
                
                # SOFT DELETE: Set status to Inactive
                cursor.execute(
                    "UPDATE Student SET Status = 'Inactive' WHERE StudentID = ?", 
                    (student_id,)
                )
                
                # Get class and section for enrollment updates
                cursor.execute(
                    "SELECT ClassID, SectionID FROM Student WHERE StudentID = ?",
                    (student_id,)
                )
                result = cursor.fetchone()
                
                if result:
                    class_id, section_id = result
                    
                    # Update class enrollment count
                    if class_id:
                        cursor.execute("""
                            UPDATE Class 
                            SET CurrentEnrollment = (
                                SELECT COUNT(*) 
                                FROM Student 
                                WHERE ClassID = ? AND Status = 'Active'
                            )
                            WHERE ClassID = ?
                        """, (class_id, class_id))
                    
                    # Update section enrollment count
                    if section_id:
                        cursor.execute("""
                            UPDATE Section 
                            SET CurrentStudents = (
                                SELECT COUNT(*) 
                                FROM Student 
                                WHERE SectionID = ? AND Status = 'Active'
                            )
                            WHERE SectionID = ?
                        """, (section_id, section_id))
                
                # Commit transaction
                cursor.execute("COMMIT")
                self.db_handler.connection.commit()
                cursor.close()
                
                self.load_students()
                self.statusBar().showMessage(f"Student {student_id} deactivated successfully")
                
            except Exception as e:
                # Rollback on error
                try:
                    cursor.execute("ROLLBACK")
                except:
                    pass
                QMessageBox.critical(self, "Error", f"Failed to deactivate student: {str(e)}")
                traceback.print_exc()
                try:
                    cursor.close()
                except:
                    pass
    
    def load_teachers(self):
        """Load teachers from database"""
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT 
                    TeacherID, FullName, Qualification, Specialization,
                    Phone, Email, Salary, 
                    CONVERT(varchar, JoiningDate, 23) as JoiningDate, 
                    Status
                FROM Teacher 
                ORDER BY FullName
            """)
            teachers = cursor.fetchall()
            cursor.close()
            
            self.teachers_table.setRowCount(len(teachers))
            
            for i, teacher in enumerate(teachers):
                for j in range(9):
                    value = teacher[j]
                    
                    # Handle None values
                    if value is None:
                        display_value = ""
                    # Format salary
                    elif j == 6 and value:  # Salary column
                        try:
                            display_value = f"PKR {float(value):,.2f}"
                        except:
                            display_value = "PKR 0.00"
                    # Handle date
                    elif j == 7 and isinstance(value, (datetime, str)):
                        if isinstance(value, datetime):
                            display_value = value.strftime("%Y-%m-%d")
                        else:
                            display_value = str(value)
                    else:
                        display_value = str(value) if value is not None else ""
                    
                    item = QTableWidgetItem(display_value)
                    self.teachers_table.setItem(i, j, item)
                    
                    # Color code status
                    if j == 8:  # Status column
                        status_value = teacher[8] if len(teacher) > 8 else ""
                        if status_value == 'Active':
                            item.setBackground(QColor(220, 252, 231))
                            item.setForeground(QColor(21, 128, 61))
                        else:
                            item.setBackground(QColor(254, 226, 226))
                            item.setForeground(QColor(185, 28, 28))
            
            self.statusBar().showMessage(f"Loaded {len(teachers)} teachers")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load teachers: {str(e)}")
            traceback.print_exc()
    
    def search_teachers(self):
        """Search teachers in table"""
        search_text = self.search_teacher.text().lower()
        for row in range(self.teachers_table.rowCount()):
            match = False
            for col in range(self.teachers_table.columnCount()):
                item = self.teachers_table.item(row, col)
                if item and search_text in item.text().lower():
                    match = True
                    break
            self.teachers_table.setRowHidden(row, not match)
    
    def edit_teacher(self):
        """Edit selected teacher"""
        selected_row = self.teachers_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a teacher to edit")
            return
        
        teacher_id = self.teachers_table.item(selected_row, 0).text()
        
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT * FROM Teacher WHERE TeacherID = ?
            """, (teacher_id,))
            teacher = cursor.fetchone()
            cursor.close()
            
            if teacher:
                dialog = TeacherDialog(self.db_handler, teacher, self)
                if dialog.exec_():
                    self.load_teachers()
                    self.statusBar().showMessage("Teacher updated successfully")
            else:
                QMessageBox.warning(self, "Warning", "Teacher not found")
        
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to edit teacher: {str(e)}")
            traceback.print_exc()
    
    def delete_teacher(self):
        """Delete selected teacher"""
        selected_row = self.teachers_table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Warning", "Please select a teacher to delete")
            return
        
        teacher_id = self.teachers_table.item(selected_row, 0).text()
        teacher_name = self.teachers_table.item(selected_row, 1).text()
        
        reply = QMessageBox.question(
            self, "Confirm Delete",
            f"Are you sure you want to delete teacher:\n{teacher_name} ({teacher_id})?",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                cursor = self.db_handler.connection.cursor()
                
                # Start transaction
                cursor.execute("BEGIN TRANSACTION")
                
                # Check if teacher has any assigned classes
                # Note: Assuming Teacher_Assignment table exists
                cursor.execute(
                    "SELECT COUNT(*) FROM Teacher_Assignment WHERE TeacherID = ?",
                    (teacher_id,)
                )
                class_count = cursor.fetchone()[0]
                
                if class_count > 0:
                    # Ask if they want to remove from classes first
                    reply2 = QMessageBox.question(
                        self, "Teacher Assigned to Classes",
                        f"This teacher is assigned to {class_count} class(es).\n"
                        "Do you want to remove them from all classes and delete?",
                        QMessageBox.Yes | QMessageBox.No, QMessageBox.No
                    )
                    
                    if reply2 == QMessageBox.Yes:
                        # Remove from classes
                        cursor.execute(
                            "DELETE FROM Teacher_Assignment WHERE TeacherID = ?",
                            (teacher_id,)
                        )
                    else:
                        cursor.execute("ROLLBACK")
                        cursor.close()
                        return
                
                # Delete teacher
                cursor.execute(
                    "DELETE FROM Teacher WHERE TeacherID = ?", 
                    (teacher_id,)
                )
                
                # Commit transaction
                cursor.execute("COMMIT")
                self.db_handler.connection.commit()
                cursor.close()
                
                self.load_teachers()
                self.statusBar().showMessage(f"Teacher {teacher_id} deleted successfully")
                
            except Exception as e:
                # Rollback on error
                try:
                    cursor.execute("ROLLBACK")
                except:
                    pass
                QMessageBox.critical(self, "Error", f"Failed to delete teacher: {str(e)}")
                traceback.print_exc()
                try:
                    cursor.close()
                except:
                    pass
    
    def load_fees(self):
        """Load fees from database"""
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT 
                    f.ReceiptNumber, f.StudentID, 
                    ISNULL(s.FirstName, '') + ' ' + ISNULL(s.LastName, '') as StudentName,
                    f.FeeType,
                    f.Amount, f.PaidAmount, (f.Amount - f.PaidAmount) as Balance,
                    CONVERT(varchar, f.DueDate, 23) as DueDate,
                    CONVERT(varchar, f.PaymentDate, 23) as PaymentDate,
                    f.Status
                FROM Fee f
                JOIN Student s ON f.StudentID = s.StudentID
                ORDER BY f.DueDate DESC
            """)
            fees = cursor.fetchall()
            cursor.close()
            
            self.fees_table.setRowCount(len(fees))
            
            for i, fee in enumerate(fees):
                for j in range(10):
                    value = fee[j]
                    
                    # Handle None values
                    if value is None:
                        display_value = ""
                    # Format currency columns
                    elif j in [4, 5, 6]:  # Amount columns
                        try:
                            display_value = f"PKR {float(value):,.2f}"
                        except:
                            display_value = "PKR 0.00"
                    # Handle date columns
                    elif j in [7, 8] and isinstance(value, (datetime, str)):
                        if isinstance(value, datetime):
                            display_value = value.strftime("%Y-%m-%d")
                        else:
                            display_value = str(value)
                    else:
                        display_value = str(value) if value is not None else ""
                    
                    item = QTableWidgetItem(display_value)
                    self.fees_table.setItem(i, j, item)
                    
                    # Color code status
                    if j == 9:  # Status column
                        status_value = fee[9] if len(fee) > 9 else ""
                        if status_value == 'Paid':
                            item.setBackground(QColor(220, 252, 231))
                            item.setForeground(QColor(21, 128, 61))
                        elif status_value == 'Pending':
                            item.setBackground(QColor(254, 226, 226))
                            item.setForeground(QColor(185, 28, 28))
                        elif status_value == 'Partial':
                            item.setBackground(QColor(254, 249, 195))
                            item.setForeground(QColor(133, 77, 14))
            
            # Calculate totals
            total_fees = sum(float(fee[4]) for fee in fees if fee[4])
            total_paid = sum(float(fee[5]) for fee in fees if fee[5])
            total_balance = total_fees - total_paid
            
            self.statusBar().showMessage(
                f"Fees: Total PKR {total_fees:,.2f} | "
                f"Paid PKR {total_paid:,.2f} | "
                f"Balance PKR {total_balance:,.2f}"
            )
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load fees: {str(e)}")
            traceback.print_exc()
    
    def filter_fees(self, status):
        """Filter fees by status"""
        for row in range(self.fees_table.rowCount()):
            item = self.fees_table.item(row, 9)  # Status column
            if item:
                if status == "All" or item.text() == status:
                    self.fees_table.setRowHidden(row, False)
                else:
                    self.fees_table.setRowHidden(row, True)
    
    def load_attendance(self):
        """Load attendance from database"""
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT 
                    CONVERT(varchar, a.AttendanceDate, 23) as AttendanceDate,
                    a.StudentID, 
                    ISNULL(s.FirstName, '') + ' ' + ISNULL(s.LastName, '') as StudentName,
                    c.ClassName, sec.SectionName, a.Status, a.RecordedBy
                FROM Attendance a
                JOIN Student s ON a.StudentID = s.StudentID
                JOIN Class c ON a.ClassID = c.ClassID
                JOIN Section sec ON a.SectionID = sec.SectionID
                ORDER BY a.AttendanceDate DESC
            """)
            attendance = cursor.fetchall()
            cursor.close()
            
            self.attendance_table.setRowCount(len(attendance))
            
            for i, record in enumerate(attendance):
                for j in range(7):
                    value = record[j]
                    
                    # Handle None values
                    if value is None:
                        display_value = ""
                    # Handle date
                    elif j == 0 and isinstance(value, (datetime, str)):
                        if isinstance(value, datetime):
                            display_value = value.strftime("%Y-%m-%d")
                        else:
                            display_value = str(value)
                    else:
                        display_value = str(value) if value is not None else ""
                    
                    item = QTableWidgetItem(display_value)
                    self.attendance_table.setItem(i, j, item)
                    
                    # Color code status
                    if j == 5:  # Status column
                        status_value = record[5] if len(record) > 5 else ""
                        if status_value == 'Present':
                            item.setBackground(QColor(220, 252, 231))
                            item.setForeground(QColor(21, 128, 61))
                        elif status_value == 'Absent':
                            item.setBackground(QColor(254, 226, 226))
                            item.setForeground(QColor(185, 28, 28))
                        elif status_value == 'Late':
                            item.setBackground(QColor(254, 249, 195))
                            item.setForeground(QColor(133, 77, 14))
                        else:  # Leave or other
                            item.setBackground(QColor(219, 234, 254))
                            item.setForeground(QColor(29, 78, 216))
            
            present_count = sum(1 for r in attendance if len(r) > 5 and r[5] == 'Present')
            total_count = len(attendance)
            percentage = (present_count / total_count * 100) if total_count > 0 else 0
            
            self.statusBar().showMessage(
                f"Attendance: {present_count}/{total_count} present ({percentage:.1f}%)"
            )
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load attendance: {str(e)}")
            traceback.print_exc()
    
    def filter_attendance(self, period):
        """Filter attendance by period"""
        current_date = QDate.currentDate()
        
        for row in range(self.attendance_table.rowCount()):
            date_item = self.attendance_table.item(row, 0)
            if date_item:
                date_str = date_item.text()
                if date_str:
                    try:
                        record_date = QDate.fromString(date_str, "yyyy-MM-dd")
                        
                        if period == "Today":
                            show = record_date == current_date
                        elif period == "This Week":
                            show = record_date.daysTo(current_date) <= 7
                        elif period == "This Month":
                            show = (record_date.year() == current_date.year() and 
                                   record_date.month() == current_date.month())
                        else:  # All
                            show = True
                        
                        self.attendance_table.setRowHidden(row, not show)
                    except:
                        pass
    
    def load_subjects_old(self):
        """Load subjects data (keeping old method for backward compatibility)"""
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT SubjectID, SubjectCode, SubjectName, SubjectType, 
                       Category, TotalMarks, IsLabSubject
                FROM Subject 
                ORDER BY SubjectName
            """)
            subjects = cursor.fetchall()
            cursor.close()
            
            dialog = TableDialog("Subjects", [
                "ID", "Code", "Name", "Type", "Category", "Total Marks", "Lab Subject"
            ], subjects, self)
            dialog.exec_()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load subjects: {str(e)}")
            traceback.print_exc()
    
    def load_classes(self):
        """Load classes data"""
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT ClassID, ClassName, Level, TotalSeats, CurrentEnrollment,
                       MonthlyFee, AnnualFee
                FROM Class 
                ORDER BY Level, ClassName
            """)
            classes = cursor.fetchall()
            cursor.close()
            
            formatted_classes = []
            for c in classes:
                formatted = list(c)
                # Format fees
                if c[5]:  # MonthlyFee
                    try:
                        formatted[5] = f"PKR {float(c[5]):,.2f}"
                    except:
                        formatted[5] = "PKR 0.00"
                if c[6]:  # AnnualFee
                    try:
                        formatted[6] = f"PKR {float(c[6]):,.2f}"
                    except:
                        formatted[6] = "PKR 0.00"
                formatted_classes.append(formatted)
            
            dialog = TableDialog("Classes", [
                "ID", "Name", "Level", "Total Seats", "Current Enrollment",
                "Monthly Fee", "Annual Fee"
            ], formatted_classes, self)
            dialog.exec_()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load classes: {str(e)}")
            traceback.print_exc()
    
    def load_sections(self):
        """Load sections data"""
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT s.SectionID, s.SectionName, c.ClassName, 
                       s.MaxStudents, s.CurrentStudents, s.RoomNumber
                FROM Section s
                JOIN Class c ON s.ClassID = c.ClassID
                ORDER BY c.ClassName, s.SectionName
            """)
            sections = cursor.fetchall()
            cursor.close()
            
            dialog = TableDialog("Sections", [
                "ID", "Section Name", "Class", "Max Students", 
                "Current Students", "Room Number"
            ], sections, self)
            dialog.exec_()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load sections: {str(e)}")
            traceback.print_exc()
    
    def load_exams_old(self):
        """Load exams data (keeping old method for backward compatibility)"""
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT e.ExamID, e.ExamName, c.ClassName, 
                       CONVERT(varchar, e.ExamDate, 23) as ExamDate,
                       e.TotalMarks, e.PassingMarks, e.Status
                FROM Exam e
                LEFT JOIN Class c ON e.ClassID = c.ClassID
                ORDER BY e.ExamDate DESC
            """)
            exams = cursor.fetchall()
            cursor.close()
            
            dialog = TableDialog("Exams", [
                "ID", "Name", "Class", "Date", "Total Marks", "Passing Marks", "Status"
            ], exams, self)
            dialog.exec_()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load exams: {str(e)}")
            traceback.print_exc()
    
    def load_grades_old(self):
        """Load grades data (keeping old method for backward compatibility)"""
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT g.StudentID, 
                       ISNULL(s.FirstName, '') + ' ' + ISNULL(s.LastName, '') as StudentName,
                       sub.SubjectName, 
                       e.ExamName, g.MarksObtained, g.TotalMarks,
                       g.Percentage, g.Grade, 
                       CASE WHEN g.IsPassed = 1 THEN 'Pass' ELSE 'Fail' END as Result
                FROM Grade g
                JOIN Student s ON g.StudentID = s.StudentID
                JOIN Subject sub ON g.SubjectID = sub.SubjectID
                JOIN Exam e ON g.ExamID = e.ExamID
                ORDER BY e.ExamDate DESC
            """)
            grades = cursor.fetchall()
            cursor.close()
            
            dialog = TableDialog("Grades", [
                "Student ID", "Student Name", "Subject", "Exam",
                "Marks Obtained", "Total Marks", "Percentage", "Grade", "Result"
            ], grades, self)
            dialog.exec_()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load grades: {str(e)}")
            traceback.print_exc()
    
    def load_guardians(self):
        """Load guardians data"""
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT g.GuardianID, g.Name, g.Relationship, 
                       ISNULL(s.FirstName, '') + ' ' + ISNULL(s.LastName, '') as StudentName,
                       g.Phone, g.Email, g.Occupation
                FROM Guardian g
                JOIN Student s ON g.StudentID = s.StudentID
                WHERE g.IsPrimaryGuardian = 1
                ORDER BY g.Name
            """)
            guardians = cursor.fetchall()
            cursor.close()
            
            dialog = TableDialog("Guardians", [
                "ID", "Guardian Name", "Relationship", "Student Name",
                "Phone", "Email", "Occupation"
            ], guardians, self)
            dialog.exec_()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load guardians: {str(e)}")
            traceback.print_exc()
    
    def load_academic_years(self):
        """Load academic years data"""
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT AcademicYearID, YearName, 
                       CONVERT(varchar, StartDate, 23) as StartDate,
                       CONVERT(varchar, EndDate, 23) as EndDate,
                       Status
                FROM AcademicYear 
                ORDER BY StartDate DESC
            """)
            years = cursor.fetchall()
            cursor.close()
            
            dialog = TableDialog("Academic Years", [
                "ID", "Year Name", "Start Date", "End Date", "Status"
            ], years, self)
            dialog.exec_()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load academic years: {str(e)}")
            traceback.print_exc()
    
    def load_system_settings(self):
        """Load system settings"""
        try:
            cursor = self.db_handler.connection.cursor()
            cursor.execute("""
                SELECT SettingKey, SettingValue, SettingType, Category, Description
                FROM SystemSettings 
                ORDER BY Category, SettingKey
            """)
            settings = cursor.fetchall()
            cursor.close()
            
            dialog = TableDialog("System Settings", [
                "Key", "Value", "Type", "Category", "Description"
            ], settings, self)
            dialog.exec_()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load system settings: {str(e)}")
            traceback.print_exc()
    
    # Dialog methods
    def show_add_student_dialog(self):
        """Show add student dialog"""
        dialog = AddStudentTransactionDialog(self.db_handler, self)
        if dialog.exec_():
            self.load_students()
            self.statusBar().showMessage("Student added successfully")
    
    def show_fee_payment_dialog(self):
        """Show fee payment dialog"""
        dialog = FeePaymentDialog(self.db_handler, self)
        if dialog.exec_():
            self.load_fees()
            self.statusBar().showMessage("Fee payment processed successfully")
    
    def show_attendance_dialog(self):
        """Show attendance dialog"""
        dialog = BulkAttendanceDialog(self.db_handler, self)
        if dialog.exec_():
            self.load_attendance()
            self.statusBar().showMessage("Attendance recorded successfully")
    
    def show_add_teacher_dialog(self):
        """Show add teacher dialog"""
        dialog = TeacherDialog(self.db_handler, None, self)
        if dialog.exec_():
            self.load_teachers()
            self.statusBar().showMessage("Teacher added successfully")
    
    def manage_classes_sections(self):
        """Show class and section management dialog"""
        try:
            dialog = ClassSectionManagementDialog(self.db_handler, self)
            dialog.exec_()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to open class/section management: {str(e)}")
    
    def refresh_all_data(self):
        """Refresh all data"""
        self.load_students()
        self.load_teachers()
        self.load_fees()
        self.load_attendance()
        self.load_exams()
        self.load_grades()
        self.load_subjects()
        self.statusBar().showMessage("All data refreshed")
    
    def show_about(self):
        """Show about dialog"""
        about_text = """
        <h2>Pakistani Academic Management System</h2>
        <p><b>Version:</b> 2.0 Professional Edition</p>
        <p><b>Features:</b></p>
        <ul>
            <li>Complete Student Management (CRUD Operations)</li>
            <li>Complete Teacher Management (CRUD Operations)</li>
            <li>Complete Exam Management (CRUD Operations)</li>
            <li>Complete Grade Management (CRUD Operations)</li>
            <li>Complete Subject Management (CRUD Operations)</li>
            <li>Fee Management with Real-time Reporting</li>
            <li>Attendance Tracking with Analytics</li>
            <li>Examination and Grade Management</li>
            <li>Transactional Database Operations</li>
            <li>Professional User Interface</li>
        </ul>
        <p><b>Database:</b> SQL Server with ACID Compliance</p>
        <p><b>Frontend:</b> PyQt5 Python Application</p>
        <p><b>Currency:</b> Pakistani Rupee (PKR)</p>
        """
        QMessageBox.about(self, "About", about_text)

class TableDialog(QDialog):
    """Dialog for displaying table data"""
    def __init__(self, title, headers, data, parent=None):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setGeometry(300, 200, 900, 600)
        
        layout = QVBoxLayout(self)
        
        # Create table
        table = QTableWidget()
        table.setRowCount(len(data))
        table.setColumnCount(len(headers))
        table.setHorizontalHeaderLabels(headers)
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        
        # Populate table
        for i, row in enumerate(data):
            for j, value in enumerate(row):
                # Handle None values and convert to string
                display_value = str(value) if value is not None else ""
                item = QTableWidgetItem(display_value)
                table.setItem(i, j, item)
        
        layout.addWidget(table)
        
        # Close button
        button_box = QDialogButtonBox(QDialogButtonBox.Close)
        button_box.rejected.connect(self.reject)
        layout.addWidget(button_box)