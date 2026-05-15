# database_handler_transaction.py
import pyodbc
import hashlib
import json
from datetime import datetime
from typing import Optional, Dict, List, Tuple, Any

class DatabaseHandler:
    def __init__(self):
        self.connection = None
        self.cursor = None
        self.connect()
    
    def connect(self):
        """Connect to SQL Server database"""
        try:
            # Try different connection strings
            connection_strings = [
                "DRIVER={ODBC Driver 17 for SQL Server};SERVER=localhost\\SQLEXPRESS;DATABASE=PakistaniAcademicManagement;Trusted_Connection=yes;"
            ]
            
            for conn_str in connection_strings:
                try:
                    self.connection = pyodbc.connect(conn_str)
                    self.connection.autocommit = False  # Manual transaction control
                    self.cursor = self.connection.cursor()
                    print(f"✓ Database connected: {conn_str[:50]}...")
                    return True
                except Exception as e:
                    print(f"✗ Connection attempt failed: {e}")
                    continue
            
            raise Exception("All connection attempts failed!")
            
        except Exception as e:
            print(f"✗ Database connection failed: {e}")
            return False
    
    def execute_transaction(self, procedure_name: str, params: tuple) -> Tuple[bool, str, Dict]:
        """
        Execute a stored procedure with transaction handling
        Returns: (success, message, data)
        """
        try:
            # Prepare output parameters
            output_params = []
            param_placeholders = []
            
            for i, param in enumerate(params):
                if isinstance(param, dict) and param.get('is_output', False):
                    # Output parameter
                    output_params.append({
                        'name': param['name'],
                        'type': param['type'],
                        'value': None
                    })
                    param_placeholders.append('? OUTPUT')
                else:
                    # Input parameter
                    param_placeholders.append('?')
            
            # Build SQL
            sql = f"EXEC {procedure_name} " + ', '.join(param_placeholders)
            
            # Execute
            self.cursor.execute(sql, *params)
            
            # Get results
            if self.cursor.description:
                columns = [column[0] for column in self.cursor.description]
                rows = []
                for row in self.cursor.fetchall():
                    rows.append(dict(zip(columns, row)))
                data = rows
            else:
                data = {}
            
            # Commit transaction
            self.connection.commit()
            
            return True, "Transaction completed successfully", data
            
        except Exception as e:
            # Rollback on error
            if self.connection:
                try:
                    self.connection.rollback()
                except:
                    pass
            return False, f"Transaction failed: {str(e)}", {}
    
    def authenticate_user(self, username: str, password: str) -> Optional[Dict]:
        """Authenticate user with transaction safety"""
        try:
            password_hash = hashlib.sha256(password.encode()).hexdigest()
            
            self.cursor.execute("""
                SELECT UserID, Username, UserType, AssociatedID 
                FROM Users 
                WHERE Username = ? AND PasswordHash = ? AND IsActive = 1
            """, (username, password_hash))
            
            user = self.cursor.fetchone()
            if user:
                # Update last login in transaction
                self.cursor.execute(
                    "UPDATE Users SET LastLogin = GETDATE() WHERE UserID = ?", 
                    user[0]
                )
                self.connection.commit()
                
                return {
                    'user_id': user[0],
                    'username': user[1],
                    'user_type': user[2],
                    'associated_id': user[3]
                }
            return None
            
        except Exception as e:
            if self.connection:
                self.connection.rollback()
            print(f"Authentication error: {e}")
            return None
    
    def add_student_transactional(self, student_data: Dict) -> Tuple[bool, str]:
        """Add student using transactional stored procedure"""
        try:
            # Handle optional fields properly
            # Convert empty strings to None for database constraints
            email = student_data.get('email')
            if email == '':  # If empty string
                email = None  # Convert to None for database
            
            cnic = student_data.get('cnic')  # If you have CNIC field
            if cnic == '':
                cnic = None
            
            guardian_cnic = student_data.get('guardian_cnic')
            if guardian_cnic == '':
                guardian_cnic = None
            
            # Prepare parameters for stored procedure
            params = (
                student_data.get('student_id', ''),
                student_data['first_name'],
                student_data['last_name'],
                student_data['dob'],
                student_data['gender'],
                student_data['address'],
                student_data['city'],
                student_data['province'],
                student_data.get('phone', ''),
                email,  # This will be None if not provided
                student_data['admission_date'],
                student_data['class_id'],
                student_data['section_id'],
                student_data.get('roll_number', 0),
                student_data['guardian_name'],
                student_data['relationship'],
                student_data['guardian_phone'],
                guardian_cnic  # This will be None if not provided
            )
            
            # Rest of your code remains the same...
            original_autocommit = self.connection.autocommit
            self.connection.autocommit = False
            
            try:
                sql = """
                    DECLARE @ResultMessage NVARCHAR(500);
                    DECLARE @ResultCode INT;
                    
                    EXEC sp_AddStudentWithGuardian_Transaction 
                        @StudentID = ?,
                        @FirstName = ?,
                        @LastName = ?,
                        @DateOfBirth = ?,
                        @Gender = ?,
                        @Address = ?,
                        @City = ?,
                        @Province = ?,
                        @Phone = ?,
                        @Email = ?,
                        @DateOfAdmission = ?,
                        @ClassID = ?,
                        @SectionID = ?,
                        @RollNumber = ?,
                        @GuardianName = ?,
                        @Relationship = ?,
                        @GuardianPhone = ?,
                        @GuardianCNIC = ?,
                        @ResultMessage = @ResultMessage OUTPUT,
                        @ResultCode = @ResultCode OUTPUT;
                    
                    SELECT @ResultMessage AS Message, @ResultCode AS Code;
                """
                
                self.cursor.execute(sql, params)
                result = self.cursor.fetchone()
                
                if result:
                    if result.Code == 0:
                        self.connection.commit()
                        return True, result.Message
                    else:
                        self.connection.rollback()
                        return False, result.Message
                else:
                    self.connection.rollback()
                    return False, "No result returned"
                    
            finally:
                self.connection.autocommit = original_autocommit
                
        except Exception as e:
            if self.connection:
                self.connection.rollback()
            return False, f"Database error: {str(e)}"
    
    def process_fee_payment(self, payment_data: Dict) -> Tuple[bool, str, str]:
        """Process fee payment transactionally"""
        try:
            # Call stored procedure
            self.cursor.execute("""
                DECLARE @ReceiptNumber NVARCHAR(20);
                DECLARE @ResultMessage NVARCHAR(500);
                DECLARE @ResultCode INT;
                
                EXEC sp_ProcessFeePayment 
                    @StudentID = ?,
                    @FeeType = ?,
                    @Amount = ?,
                    @PaidAmount = ?,
                    @PaymentMode = ?,
                    @CollectedBy = ?,
                    @ReceiptNumber = @ReceiptNumber OUTPUT,
                    @ResultMessage = @ResultMessage OUTPUT,
                    @ResultCode = @ResultCode OUTPUT;
                
                SELECT @ReceiptNumber AS Receipt, @ResultMessage AS Message, @ResultCode AS Code;
            """, (
                payment_data['student_id'],
                payment_data['fee_type'],
                payment_data['amount'],
                payment_data['paid_amount'],
                payment_data['payment_mode'],
                payment_data['collected_by']
            ))
            
            result = self.cursor.fetchone()
            self.connection.commit()
            
            if result:
                return result.Code == 0, result.Message, result.Receipt
            return False, "Payment processing failed", ""
            
        except Exception as e:
            if self.connection:
                self.connection.rollback()
            return False, f"Payment error: {str(e)}", ""
    
    def record_attendance_bulk(self, attendance_data: Dict) -> Tuple[bool, str]:
        """Record bulk attendance transactionally - FIXED to handle both 'records' and 'attendance_data' keys"""
        try:
            print(f"DEBUG: Received attendance data keys: {attendance_data.keys()}")
            
            # Handle both 'records' and 'attendance_data' keys for backward compatibility
            if 'records' in attendance_data:
                records = attendance_data['records']
            elif 'attendance_data' in attendance_data:
                records = attendance_data['attendance_data']
                print("DEBUG: Using 'attendance_data' key (deprecated)")
            else:
                return False, "No attendance records found. Missing 'records' key."
            
            # Validate required fields
            required_fields = ['class_id', 'section_id', 'date', 'recorded_by']
            for field in required_fields:
                if field not in attendance_data:
                    return False, f"Missing required field: {field}"
            
            # Validate records
            if not records:
                return False, "No attendance records provided"
            
            print(f"DEBUG: Processing {len(records)} attendance records")
            print(f"DEBUG: Class: {attendance_data['class_id']}, Section: {attendance_data['section_id']}")
            print(f"DEBUG: First record: {records[0] if records else 'No records'}")
            
            # Convert attendance data to JSON
            formatted_records = []
            for record in records:
                # Check if record is a dictionary or tuple/list
                if isinstance(record, dict):
                    if 'StudentID' in record and 'Status' in record:
                        formatted_records.append({
                            "StudentID": str(record['StudentID']).strip(),
                            "Status": str(record['Status']).strip()
                        })
                    else:
                        print(f"WARNING: Invalid record format (dict): {record}")
                elif isinstance(record, (list, tuple)) and len(record) >= 2:
                    # Handle list/tuple format: [student_id, status]
                    formatted_records.append({
                        "StudentID": str(record[0]).strip(),
                        "Status": str(record[1]).strip()
                    })
                else:
                    print(f"WARNING: Skipping invalid record format: {record}")
            
            if not formatted_records:
                return False, "No valid attendance records found"
            
            json_data = json.dumps(formatted_records)
            print(f"DEBUG: JSON data (first 200 chars): {json_data[:200]}...")
            
            # Call stored procedure
            self.cursor.execute("""
                DECLARE @ResultMessage NVARCHAR(500);
                DECLARE @ResultCode INT;
                
                EXEC sp_RecordBulkAttendance 
                    @ClassID = ?,
                    @SectionID = ?,
                    @AttendanceDate = ?,
                    @AttendanceData = ?,
                    @RecordedBy = ?,
                    @ResultMessage = @ResultMessage OUTPUT,
                    @ResultCode = @ResultCode OUTPUT;
                
                SELECT @ResultMessage AS Message, @ResultCode AS Code;
            """, (
                str(attendance_data['class_id']).strip(),
                str(attendance_data['section_id']).strip(),
                str(attendance_data['date']),  # Ensure it's a string
                json_data,
                str(attendance_data['recorded_by']).strip()
            ))
            
            result = self.cursor.fetchone()
            self.connection.commit()
            
            if result:
                # Access result attributes safely
                message = getattr(result, 'Message', str(result))
                code = getattr(result, 'Code', 1)  # Default to error if not found
                
                success = (code == 0)
                return success, message
            else:
                return False, "No result returned from stored procedure"
                
        except Exception as e:
            if self.connection:
                try:
                    self.connection.rollback()
                except:
                    pass
            
            error_msg = f"Attendance error: {str(e)}"
            print(f"ERROR: {error_msg}")
            import traceback
            traceback.print_exc()
            
            return False, f"Failed to record attendance: {str(e)}"
        
    def transfer_student(self, transfer_data: Dict) -> Tuple[bool, str]:
        """Transfer student transactionally"""
        try:
            self.cursor.execute("""
                DECLARE @ResultMessage NVARCHAR(500);
                DECLARE @ResultCode INT;
                
                EXEC sp_TransferStudent 
                    @StudentID = ?,
                    @NewClassID = ?,
                    @NewSectionID = ?,
                    @NewRollNumber = ?,
                    @TransferDate = ?,
                    @TransferReason = ?,
                    @TransferredBy = ?,
                    @ResultMessage = @ResultMessage OUTPUT,
                    @ResultCode = @ResultCode OUTPUT;
                
                SELECT @ResultMessage AS Message, @ResultCode AS Code;
            """, (
                transfer_data['student_id'],
                transfer_data['new_class_id'],
                transfer_data['new_section_id'],
                transfer_data['new_roll_number'],
                transfer_data['transfer_date'],
                transfer_data['transfer_reason'],
                transfer_data['transferred_by']
            ))
            
            result = self.cursor.fetchone()
            self.connection.commit()
            
            if result:
                return result.Code == 0, result.Message
            return False, "Student transfer failed"
            
        except Exception as e:
            if self.connection:
                self.connection.rollback()
            return False, f"Transfer error: {str(e)}"
    
    # ============= ADD THESE MISSING METHODS =============
    
    def get_students(self, class_id=None, section_id=None, active_only=True):
        """Get students with optional filters - FIXED INDENTATION"""
        try:
            query = """
                SELECT s.StudentID, s.FullName, s.RollNumber, s.Gender, 
                       s.DateOfBirth, s.Phone, s.Email, s.Status,
                       c.ClassName, sec.SectionName,
                       g.Name AS GuardianName, g.Phone AS GuardianPhone
                FROM Student s
                LEFT JOIN Class c ON s.ClassID = c.ClassID
                LEFT JOIN Section sec ON s.SectionID = sec.SectionID
                LEFT JOIN Guardian g ON s.StudentID = g.StudentID AND g.IsPrimaryGuardian = 1
                WHERE 1=1
            """
            params = []
            
            if active_only:
                query += " AND s.Status = 'Active'"
            if class_id:
                query += " AND s.ClassID = ?"
                params.append(class_id)
            if section_id:
                query += " AND s.SectionID = ?"
                params.append(section_id)
            
            query += " ORDER BY s.RollNumber"
            
            self.cursor.execute(query, params)
            columns = [column[0] for column in self.cursor.description]
            
            # Convert to list of dictionaries
            result = []
            for row in self.cursor.fetchall():
                student_dict = {}
                for i, col in enumerate(columns):
                    if i < len(row):
                        student_dict[col] = row[i]
                    else:
                        student_dict[col] = ''
                result.append(student_dict)
            
            return result
            
        except Exception as e:
            print(f"Error fetching students: {e}")
            return []
    
    def get_all_teachers(self):
        """Get all teachers from database"""
        try:
            query = """
                SELECT 
                    TeacherID, 
                    FullName, 
                    Qualification, 
                    Specialization, 
                    Phone,
                    Status
                FROM Teacher 
                ORDER BY FullName
            """
            self.cursor.execute(query)
            teachers = self.cursor.fetchall()
            
            # Convert to list of dictionaries for easier handling
            columns = ['TeacherID', 'FullName', 'Qualification', 'Specialization', 'Phone', 'Status']
            result = []
            for row in teachers:
                teacher_dict = {}
                for i, col in enumerate(columns):
                    if i < len(row):
                        teacher_dict[col] = row[i]
                    else:
                        teacher_dict[col] = ''
                result.append(teacher_dict)
            
            return result
            
        except Exception as e:
            print(f"Error getting teachers: {e}")
            return []
    
    def get_classes(self):
        """Get all classes"""
        try:
            self.cursor.execute("SELECT ClassID, ClassName FROM Class ORDER BY Level, ClassName")
            return [{'id': row[0], 'name': row[1]} for row in self.cursor.fetchall()]
        except Exception as e:
            print(f"Error getting classes: {e}")
            return []
    
    def get_sections(self, class_id=None):
        """Get sections, optionally filtered by class"""
        try:
            if class_id:
                self.cursor.execute(
                    "SELECT SectionID, SectionName FROM Section WHERE ClassID = ? ORDER BY SectionName",
                    (class_id,)
                )
            else:
                self.cursor.execute("SELECT SectionID, SectionName FROM Section ORDER BY ClassID, SectionName")
            
            return [{'id': row[0], 'name': row[1]} for row in self.cursor.fetchall()]
        except Exception as e:
            print(f"Error getting sections: {e}")
            return []
    
    def get_student_by_id(self, student_id):
        """Get a specific student by ID"""
        try:
            self.cursor.execute("""
                SELECT s.*, c.ClassName, sec.SectionName,
                       g.Name AS GuardianName, g.Relationship, g.Phone AS GuardianPhone
                FROM Student s
                LEFT JOIN Class c ON s.ClassID = c.ClassID
                LEFT JOIN Section sec ON s.SectionID = sec.SectionID
                LEFT JOIN Guardian g ON s.StudentID = g.StudentID AND g.IsPrimaryGuardian = 1
                WHERE s.StudentID = ?
            """, (student_id,))
            
            columns = [column[0] for column in self.cursor.description]
            row = self.cursor.fetchone()
            
            if row:
                return dict(zip(columns, row))
            return None
        except Exception as e:
            print(f"Error getting student by ID: {e}")
            return None
    
    def get_teacher_by_id(self, teacher_id):
        """Get a specific teacher by ID"""
        try:
            self.cursor.execute("SELECT * FROM Teacher WHERE TeacherID = ?", (teacher_id,))
            columns = [column[0] for column in self.cursor.description]
            row = self.cursor.fetchone()
            
            if row:
                return dict(zip(columns, row))
            return None
        except Exception as e:
            print(f"Error getting teacher by ID: {e}")
            return None
    
    def update_student(self, student_id, update_data):
        """Update student information"""
        try:
            # Build dynamic update query-at runtime whatever fields are provided
            set_clauses = []#Where we will store the fields to be updated as in SET Clause in SQL
            params = []
            
            for field, value in update_data.items():
                if value is not None:
                    set_clauses.append(f"{field} = ?")
                    params.append(value)
            
            params.append(student_id)
            
            query = f"UPDATE Student SET {', '.join(set_clauses)} WHERE StudentID = ?"
            
            self.cursor.execute(query, params)
            self.connection.commit()
            return True, "Student updated successfully"
            
        except Exception as e:
            self.connection.rollback()
            return False, f"Update failed: {str(e)}"
    
    def update_teacher(self, teacher_id, update_data):
        """Update teacher information"""
        try:
            set_clauses = []
            params = []
            
            for field, value in update_data.items():
                if value is not None:
                    set_clauses.append(f"{field} = ?")
                    params.append(value)
            
            params.append(teacher_id)
            
            query = f"UPDATE Teacher SET {', '.join(set_clauses)} WHERE TeacherID = ?"
            
            self.cursor.execute(query, params)
            self.connection.commit()
            return True, "Teacher updated successfully"
            
        except Exception as e:
            self.connection.rollback()
            return False, f"Update failed: {str(e)}"
    
    # ============= TRANSACTION METHODS =============
    
    def begin_transaction(self):
        """Begin a manual transaction"""
        if self.connection:
            self.connection.autocommit = False
    
    def commit_transaction(self):
        """Commit current transaction"""
        if self.connection:
            self.connection.commit()
    
    def rollback_transaction(self):
        """Rollback current transaction"""
        if self.connection:
            self.connection.rollback()
    
    def close(self):
        """Close database connection"""
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()