from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QCheckBox,
    QLineEdit,
    QFrame,
    QSpacerItem,
    QSizePolicy,
    QPushButton,
    QFileDialog,
    QMessageBox
)

from PySide6.QtCore import Qt, QPropertyAnimation, QEasingCurve
from PySide6.QtGui import QFont

# ===== PDF Libraries =====
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch, cm
from datetime import datetime

import sys
import os


def resource_path(relative_path):
    """Get absolute path to resource, works for dev and for PyInstaller"""
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


class ModernCheckBox(QCheckBox):
    """Modern checkbox with hover effects"""
    def __init__(self, text="", parent=None):
        super().__init__(text, parent)
        self.setStyleSheet("""
            QCheckBox {
                spacing: 8px;
                font-size: 12px;
                font-weight: 500;
                color: #b0bec5;
                padding: 4px 8px;
                border-radius: 6px;
                background-color: transparent;
                border: none;
            }
            
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
                border-radius: 4px;
                border: 2px solid #2c3e50;
                background-color: #0f141c;
            }
            
            QCheckBox::indicator:checked {
                border: 2px solid #00d4ff;
                background-color: #00d4ff;
                image: url("data:image/svg+xml;utf8,<svg width='12' height='12' viewBox='0 0 12 12' xmlns='http://www.w3.org/2000/svg'><polyline points='2,6 5,9 10,3' stroke='white' stroke-width='2' fill='none' stroke-linecap='round' stroke-linejoin='round'/></svg>");
            }
            
            QCheckBox::indicator:hover {
                border: 2px solid #00d4ff;
            }
            
            QCheckBox:checked {
                color: #ffffff;
            }
            
            QCheckBox:hover {
                background-color: #1a2430;
            }
        """)
        
        self.animation = QPropertyAnimation(self, b"styleSheet")
        self.animation.setDuration(150)
        self.animation.setEasingCurve(QEasingCurve.OutCubic)


class ChecklistPanel(QWidget):
    def __init__(self):
        super().__init__()

        self.controls = {}
        self.brand_name = "Amal Stock"
        self.phone_number = "+971561600678"

        main_layout = QVBoxLayout()
        main_layout.setSpacing(6)
        main_layout.setContentsMargins(5, 5, 5, 5)

        # ===== Export PDF Button =====
        export_btn = QPushButton("📄 Export PDF Report")
        export_btn.setStyleSheet("""
            QPushButton {
                background-color: #00d4ff;
                color: #0b0f14;
                border: none;
                padding: 10px 20px;
                border-radius: 8px;
                font-weight: bold;
                font-size: 14px;
                margin-bottom: 10px;
            }
            QPushButton:hover {
                background-color: #00e5ff;
            }
            QPushButton:pressed {
                background-color: #00bcd4;
            }
        """)
        export_btn.clicked.connect(self.export_pdf)
        main_layout.addWidget(export_btn)

        # ===== Items List =====
        # Special items that should use checkboxes instead of input fields
        self.checkbox_items = ["Dead Spot", "Polarizer"]
        
        categories = {
            "🖥 HARDWARE": [
                ("CPU", None, None),
                ("RAM", "GB", None),
                ("GPU", "GB", "Model"),
                ("SSD", "Health %", None),
            ],
            "🔌 PORTS & CONNECTIVITY": [
                ("WiFi", None, None),
                ("USB", None, None),
                ("Camera", None, None),
                ("Microphone", None, None),
                ("Speaker", None, None),
            ],
            "🖥 DISPLAY & INPUT": [
                ("LCD", "Dead Spot", "Polarizer"),
                ("Keyboard", "Key Miss", None),
            ]
        }

        for category, items in categories.items():
            cat_label = QLabel(category)
            cat_label.setStyleSheet("""
                font-size: 13px;
                font-weight: bold;
                color: #00d4ff;
                padding: 8px 0 4px 0;
                border-bottom: 1px solid #1a2a3a;
                border: none;
            """)
            main_layout.addWidget(cat_label)

            for name, extra1, extra2 in items:
                row = self.create_row(name, extra1=extra1, extra2=extra2)
                main_layout.addWidget(row)

        main_layout.addStretch()
        self.setLayout(main_layout)

        self.setStyleSheet("""
            QWidget {
                background-color: transparent;
                border: none;
            }
            QFrame {
                border: none;
            }
            QLabel {
                border: none;
            }
        """)

    def create_row(self, name, ok_text="✓ Pass", fail_text="✗ Fail", extra1=None, extra2=None):
        frame = QFrame()
        frame.setStyleSheet("""
            QFrame {
                background-color: #0f151e;
                margin: 1px;
                border: none;
            }
            QFrame:hover {
                background-color: #131b26;
                border: none;
            }
            QLabel {
                color: #cfd8dc;
                font-size: 12px;
                font-weight: 500;
                border: none;
            }
            QLineEdit {
                background-color: #0a0f16;
                border: 1px solid #1a2a3a;
                border-radius: 4px;
                padding: 2px 6px;
                color: #e6e6e6;
                font-size: 11px;
                min-height: 20px;
                max-height: 20px;
            }
            QLineEdit:focus {
                border: 1px solid #00d4ff;
                background-color: #0f1a24;
            }
            QLineEdit:disabled {
                color: #4a5a6a;
                border-color: #1a1a2a;
            }
            QCheckBox {
                border: none;
            }
            QCheckBox::indicator {
                width: 10px;
                height: 10px;
                border-radius: 5px;
                border: 2px solid #2c3e50;
            }
            QCheckBox::indicator:checked {
                border: 2px solid #00d4ff;
                background-color: #00d4ff;
            }
            QPushButton {
                border: none;
            }
        """)

        row = QHBoxLayout()
        row.setContentsMargins(8, 4, 8, 4)
        row.setSpacing(6)

        lbl = QLabel(name)
        lbl.setFixedWidth(85)
        lbl.setStyleSheet("""
            font-weight: 600;
            color: #e6e6e6;
            border: none;
        """)

        ok = ModernCheckBox(ok_text)
        fail = ModernCheckBox(fail_text)

        ok.setChecked(False)
        fail.setChecked(False)

        ok.toggled.connect(
            lambda checked, o=ok, f=fail: self.only_one(checked, o, f)
        )
        fail.toggled.connect(
            lambda checked, o=fail, f=ok: self.only_one(checked, o, f)
        )

        row.addWidget(lbl)
        row.addWidget(ok)
        row.addWidget(fail)

        self.controls[name] = {
            "ok": ok,
            "fail": fail
        }

        # ===== Handle extra fields =====
        if extra1:
            # Check if this extra field should be a checkbox
            if extra1 in self.checkbox_items:
                # Add as checkbox group
                extra_label = QLabel(extra1)
                extra_label.setStyleSheet("color: #78909c; font-size: 10px; border: none;")
                row.addWidget(extra_label)
                
                extra_ok = ModernCheckBox("✓")
                extra_fail = ModernCheckBox("✗")
                extra_ok.setChecked(False)
                extra_fail.setChecked(False)
                
                extra_ok.toggled.connect(
                    lambda checked, o=extra_ok, f=extra_fail: self.only_one(checked, o, f)
                )
                extra_fail.toggled.connect(
                    lambda checked, o=extra_fail, f=extra_ok: self.only_one(checked, o, f)
                )
                
                row.addWidget(extra_ok)
                row.addWidget(extra_fail)
                
                self.controls[name][extra1] = {
                    "ok": extra_ok,
                    "fail": extra_fail
                }
            else:
                # Regular input field
                label1 = QLabel(extra1)
                label1.setStyleSheet("color: #78909c; font-size: 10px; border: none;")
                row.addWidget(label1)

                e1 = QLineEdit()
                e1.setFixedWidth(65)
                e1.setPlaceholderText("...")
                row.addWidget(e1)
                self.controls[name][extra1] = e1

        if extra2:
            # Check if this extra field should be a checkbox
            if extra2 in self.checkbox_items:
                extra_label = QLabel(extra2)
                extra_label.setStyleSheet("color: #78909c; font-size: 10px; border: none;")
                row.addWidget(extra_label)
                
                extra_ok = ModernCheckBox("✓")
                extra_fail = ModernCheckBox("✗")
                extra_ok.setChecked(False)
                extra_fail.setChecked(False)
                
                extra_ok.toggled.connect(
                    lambda checked, o=extra_ok, f=extra_fail: self.only_one(checked, o, f)
                )
                extra_fail.toggled.connect(
                    lambda checked, o=extra_fail, f=extra_ok: self.only_one(checked, o, f)
                )
                
                row.addWidget(extra_ok)
                row.addWidget(extra_fail)
                
                self.controls[name][extra2] = {
                    "ok": extra_ok,
                    "fail": extra_fail
                }
            else:
                label2 = QLabel(extra2)
                label2.setStyleSheet("color: #78909c; font-size: 10px; border: none;")
                row.addWidget(label2)

                e2 = QLineEdit()
                if extra2 == "Model":
                    e2.setFixedWidth(100)
                else:
                    e2.setFixedWidth(65)
                e2.setPlaceholderText("...")
                row.addWidget(e2)
                self.controls[name][extra2] = e2

        row.addStretch()
        frame.setLayout(row)

        return frame

    def only_one(self, checked, selected, other):
        if checked:
            other.setChecked(False)

    def set_ok(self, test_name):
        if test_name in self.controls:
            self.controls[test_name]["ok"].setChecked(True)
            self.controls[test_name]["fail"].setChecked(False)

    def set_fail(self, test_name):
        if test_name in self.controls:
            self.controls[test_name]["fail"].setChecked(True)
            self.controls[test_name]["ok"].setChecked(False)

    def get_data(self):
        result = {}
        for name, data in self.controls.items():
            row_data = {
                "ok": data["ok"].isChecked(),
                "fail": data["fail"].isChecked()
            }
            for key, value in data.items():
                if key not in ['ok', 'fail']:
                    if isinstance(value, dict):
                        # Handle checkbox type extras (Dead Spot, Polarizer)
                        row_data[key] = {
                            "ok": value["ok"].isChecked(),
                            "fail": value["fail"].isChecked()
                        }
                    elif isinstance(value, QLineEdit):
                        row_data[key] = value.text()
            result[name] = row_data
        return result

    def reset_all(self):
        for data in self.controls.values():
            data["ok"].setChecked(False)
            data["fail"].setChecked(False)
            for key, value in data.items():
                if key not in ['ok', 'fail']:
                    if isinstance(value, dict):
                        value["ok"].setChecked(False)
                        value["fail"].setChecked(False)
                    elif isinstance(value, QLineEdit):
                        value.clear()

    # ================= EXPORT PDF =================
    def export_pdf(self):
        try:
            checklist_data = self.get_data()
            
            # Save file dialog
            default_filename = f"Checklist_Report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
            file_path, _ = QFileDialog.getSaveFileName(
                self,
                "Save PDF Report",
                default_filename,
                "PDF Files (*.pdf)"
            )

            if not file_path:
                return

            # Generate PDF
            self.generate_pdf(file_path, checklist_data)

            QMessageBox.information(
                self,
                "Success",
                f"PDF report saved successfully!\n{file_path}"
            )

        except Exception as e:
            QMessageBox.critical(
                self,
                "Error",
                f"Failed to generate PDF: {str(e)}"
            )

    def generate_pdf(self, file_path, checklist_data):
        doc = SimpleDocTemplate(
            file_path,
            pagesize=A4,
            topMargin=1*cm,
            bottomMargin=1*cm,
            leftMargin=1.5*cm,
            rightMargin=1.5*cm
        )

        styles = getSampleStyleSheet()
        
        # ===== Custom Styles =====
        styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=styles['Heading1'],
            fontSize=22,
            textColor=colors.HexColor('#00d4ff'),
            alignment=1,
            spaceAfter=10
        ))
        
        styles.add(ParagraphStyle(
            name='SubTitle',
            parent=styles['Normal'],
            fontSize=12,
            textColor=colors.HexColor('#4a5a6a'),
            alignment=1,
            spaceAfter=20
        ))
        
        styles.add(ParagraphStyle(
            name='SectionTitle',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#00d4ff'),
            spaceAfter=10,
            spaceBefore=15
        ))
        
        styles.add(ParagraphStyle(
            name='Footer',
            parent=styles['Normal'],
            fontSize=10,
            textColor=colors.HexColor('#78909c'),
            alignment=1,
            spaceBefore=15
        ))

        story = []

        # ===== Header =====
        story.append(Paragraph("🖥️ Amal Stock", styles['CustomTitle']))
        story.append(Paragraph("Professional Diagnostic Report", styles['SubTitle']))
        story.append(Paragraph(f"📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", styles['SubTitle']))
        story.append(Spacer(1, 0.3*inch))

        # ===== Checklist Table =====
        story.append(Paragraph("Test Checklist Results", styles['SectionTitle']))

        # Prepare table data
        table_data = [["Component", "Status", "Details"]]
        
        for component, data in checklist_data.items():
            # Determine main status
            if data.get('ok') and not data.get('fail'):
                status = "✅ Pass"
            elif data.get('fail') and not data.get('ok'):
                status = "❌ Fail"
            elif data.get('ok') and data.get('fail'):
                status = "⚠️ Both selected"
            else:
                status = "⏳ Not Tested"
            
            # Collect details including checkbox extras
            details = []
            for key, value in data.items():
                if key not in ['ok', 'fail']:
                    if isinstance(value, dict):
                        # Handle checkbox type (Dead Spot, Polarizer)
                        if value.get('ok') and not value.get('fail'):
                            details.append(f"{key}: ✅")
                        elif value.get('fail') and not value.get('ok'):
                            details.append(f"{key}: ❌")
                        elif value.get('ok') and value.get('fail'):
                            details.append(f"{key}: ⚠️")
                        else:
                            details.append(f"{key}: ⏳")
                    elif value:
                        details.append(f"{key}: {value}")
            details_text = ", ".join(details) if details else "—"
            
            table_data.append([component, status, details_text])

        # Create table with optimized column widths
        table = Table(table_data, colWidths=[3.5*cm, 2.5*cm, 8*cm])
        table.setStyle(TableStyle([
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.lightgrey),
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#00d4ff')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('ALIGN', (2, 1), (2, -1), 'LEFT'),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f5f8fa')]),
        ]))
        story.append(table)

        # ===== Footer with Brand Info =====
        story.append(Spacer(1, 0.5*inch))
        
        footer_text = f"""
        <b>Amal Stock</b><br/>
        📞 {self.phone_number}<br/>
        <font color='#78909c' size='8'>Generated by Amal Stock Diagnostic Tool</font>
        """
        story.append(Paragraph(footer_text, styles['Footer']))

        # Build PDF
        doc.build(story)

    # ================= SETTER METHODS =================
    def set_brand_name(self, name):
        """Set brand name for PDF"""
        self.brand_name = name

    def set_phone(self, phone):
        """Set phone number for PDF"""
        self.phone_number = phone