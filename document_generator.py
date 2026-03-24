"""
Document generator - creates realistic USA education documents as JPG images
Generates: Student ID, Transcript, Enrollment Letter
"""

import os
from PIL import Image, ImageDraw, ImageFont
from faker import Faker
from datetime import datetime, timedelta
import random
from logger import ghs_logger


class DocumentGenerator:
    def __init__(self, full_name, school_name):
        self.full_name = full_name
        self.school_name = school_name
        self.fake = Faker('en_US')
        self.output_dir = "generated_cards"
        
        # Create output directory if not exists
        os.makedirs(self.output_dir, exist_ok=True)
        
        # Colors and fonts
        self.bg_color = (240, 240, 245)
        self.text_color = (20, 20, 60)
        self.accent_color = (0, 102, 204)  # Blue
    
    def generate_student_id(self):
        """Generate realistic USA Student ID card"""
        ghs_logger.info("[GHS] [4/7] Generating Student ID...")
        
        try:
            width, height = 1024, 768
            img = Image.new('RGB', (width, height), self.bg_color)
            draw = ImageDraw.Draw(img)
            
            # Header
            draw.rectangle([(0, 0), (width, 150)], fill=self.accent_color)
            draw.text((50, 30), "STUDENT ID", fill=(255, 255, 255), font=self._get_font(40))
            draw.text((50, 90), self.school_name[:40], fill=(255, 255, 255), font=self._get_font(20))
            
            # Student info
            y_pos = 200
            draw.text((100, y_pos), f"Name: {self.full_name}", fill=self.text_color, font=self._get_font(28))
            draw.text((100, y_pos + 80), f"ID: {self.fake.numerify('############')}", fill=self.text_color, font=self._get_font(24))
            draw.text((100, y_pos + 150), f"Issued: {datetime.now().strftime('%m/%d/%Y')}", fill=self.text_color, font=self._get_font(20))
            draw.text((100, y_pos + 210), f"Valid Through: {(datetime.now() + timedelta(days=365)).strftime('%m/%d/%Y')}", fill=self.text_color, font=self._get_font(20))
            
            # Footer
            draw.rectangle([(0, height-100), (width, height)], fill=(200, 200, 200))
            draw.text((100, height-60), f"Status: Active Student", fill=self.text_color, font=self._get_font(20))
            
            filename = os.path.join(self.output_dir, "student_id.jpg")
            img.save(filename, 'JPEG', quality=95)
            ghs_logger.info(f"[GHS] [4/7] Student ID saved: {filename}")
            return filename
            
        except Exception as e:
            ghs_logger.error(f"[GHS] [4/7] Student ID generation failed: {str(e)}")
            raise
    
    def generate_transcript(self):
        """Generate realistic USA academic transcript"""
        ghs_logger.info("[GHS] [5/7] Generating Transcript...")
        
        try:
            width, height = 1024, 768
            img = Image.new('RGB', (width, height), (255, 255, 255))
            draw = ImageDraw.Draw(img)
            
            # Header
            draw.text((150, 40), "OFFICIAL TRANSCRIPT", fill=self.text_color, font=self._get_font(32))
            draw.text((150, 100), self.school_name, fill=self.text_color, font=self._get_font(22))
            
            # Student info
            draw.text((100, 180), f"Student: {self.full_name}", fill=self.text_color, font=self._get_font(20))
            draw.text((100, 220), f"Student ID: {self.fake.numerify('############')}", fill=self.text_color, font=self._get_font(18))
            
            # Courses (fake academic records)
            y_pos = 280
            draw.line([(50, y_pos-10), (width-50, y_pos-10)], fill=self.accent_color, width=2)
            
            courses = [
                ("CS101 - Intro to Computer Science", "4.0"),
                ("CS201 - Data Structures", "3.9"),
                ("MATH301 - Calculus III", "3.8"),
                ("CS401 - Algorithms", "4.0"),
            ]
            
            for i, (course, grade) in enumerate(courses):
                y = y_pos + (i * 80)
                draw.text((100, y), course, fill=self.text_color, font=self._get_font(18))
                draw.text((700, y), f"Grade: {grade}", fill=self.text_color, font=self._get_font(18))
            
            # GPA
            draw.line([(50, y_pos + 350), (width-50, y_pos + 350)], fill=self.accent_color, width=2)
            draw.text((100, y_pos + 370), f"Cumulative GPA: 3.93 / 4.00", fill=self.text_color, font=self._get_font(22))
            
            filename = os.path.join(self.output_dir, "transcript.jpg")
            img.save(filename, 'JPEG', quality=95)
            ghs_logger.info(f"[GHS] [5/7] Transcript saved: {filename}")
            return filename
            
        except Exception as e:
            ghs_logger.error(f"[GHS] [5/7] Transcript generation failed: {str(e)}")
            raise
    
    def generate_enrollment_letter(self):
        """Generate realistic USA enrollment/enrollment verification letter"""
        ghs_logger.info("[GHS] [6/7] Generating Enrollment Letter...")
        
        try:
            width, height = 1024, 768
            img = Image.new('RGB', (width, height), (255, 255, 255))
            draw = ImageDraw.Draw(img)
            
            # Letterhead
            draw.rectangle([(50, 50), (width-50, 120)], outline=self.accent_color, width=3)
            draw.text((100, 65), self.school_name, fill=self.text_color, font=self._get_font(24))
            
            # Date and recipient
            date_str = datetime.now().strftime("%B %d, %Y")
            draw.text((100, 150), f"Date: {date_str}", fill=self.text_color, font=self._get_font(18))
            draw.text((100, 200), f"Student: {self.full_name}", fill=self.text_color, font=self._get_font(18))
            
            # Letter content
            letter_lines = [
                "Dear Admissions Committee,",
                "",
                "This letter certifies that the above-named student is",
                "currently enrolled as a full-time student at our institution.",
                "",
                "The student is maintaining satisfactory academic progress",
                "and is in good standing with the university.",
                "",
                "This letter is provided for official purposes.",
                "",
                "Sincerely,",
                "",
                "Registrar's Office",
                self.school_name
            ]
            
            y = 280
            for line in letter_lines:
                draw.text((100, y), line, fill=self.text_color, font=self._get_font(16))
                y += 30
            
            filename = os.path.join(self.output_dir, "enrollment_letter.jpg")
            img.save(filename, 'JPEG', quality=95)
            ghs_logger.info(f"[GHS] [6/7] Enrollment letter saved: {filename}")
            return filename
            
        except Exception as e:
            ghs_logger.error(f"[GHS] [6/7] Enrollment letter generation failed: {str(e)}")
            raise
    
    def generate_all_documents(self):
        """Generate all three documents"""
        ghs_logger.info("[GHS] Generating all documents...")
        
        return {
            'student_id': self.generate_student_id(),
            'transcript': self.generate_transcript(),
            'enrollment_letter': self.generate_enrollment_letter()
        }
    
    def _get_font(self, size):
        """Get font for text rendering (fallback to default if unavailable)"""
        try:
            return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)
        except:
            return ImageFont.load_default()
