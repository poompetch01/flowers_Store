from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'poompetch_flower_secret_key_2026'

# Database path - works on both Windows and PythonAnywhere
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'flowers_store.db')

def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# ==================== HOME PAGE ====================
@app.route('/')
def index():
    """Display all flowers with categories"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get all flowers with their categories
    cursor.execute('''
        SELECT f.flower_id, f.flower_name, c.category_name, f.price, f.quantity_in_stock, f.color, f.description
        FROM Flowers f
        JOIN Categories c ON f.category_id = c.category_id
        ORDER BY f.flower_id DESC
    ''')
    flowers = cursor.fetchall()
    
    # Get all categories
    cursor.execute('SELECT * FROM Categories ORDER BY category_name')
    categories = cursor.fetchall()
    
    conn.close()
    return render_template('index.html', 
                         flowers=flowers, 
                         categories=categories,
                         page='home')

# ==================== FLOWERS CRUD ====================

@app.route('/flower/add', methods=['GET', 'POST'])
def add_flower():
    """Add new flower"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    if request.method == 'POST':
        flower_name = request.form.get('flower_name')
        category_id = request.form.get('category_id')
        price = request.form.get('price')
        quantity_in_stock = request.form.get('quantity_in_stock', 0)
        description = request.form.get('description')
        color = request.form.get('color')
        
        try:
            cursor.execute('''
                INSERT INTO Flowers (flower_name, category_id, price, quantity_in_stock, description, color)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (flower_name, category_id, price, quantity_in_stock, description, color))
            conn.commit()
            flash(f'✅ เพิ่มดอกไม้ "{flower_name}" สำเร็จ!', 'success')
        except Exception as e:
            flash(f'❌ เกิดข้อผิดพลาด: {str(e)}', 'error')
        finally:
            conn.close()
        
        return redirect(url_for('index'))
    
    # GET request - show form
    cursor.execute('SELECT * FROM Categories ORDER BY category_name')
    categories = cursor.fetchall()
    conn.close()
    
    return render_template('index.html', 
                         categories=categories,
                         page='add_flower')

@app.route('/flower/edit/<int:flower_id>', methods=['GET', 'POST'])
def edit_flower(flower_id):
    """Edit flower"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM Flowers WHERE flower_id = ?', (flower_id,))
    flower = cursor.fetchone()
    
    if not flower:
        flash('❌ ไม่พบดอกไม้ที่ต้องการแก้ไข', 'error')
        conn.close()
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        flower_name = request.form.get('flower_name')
        category_id = request.form.get('category_id')
        price = request.form.get('price')
        quantity_in_stock = request.form.get('quantity_in_stock', 0)
        description = request.form.get('description')
        color = request.form.get('color')
        
        try:
            cursor.execute('''
                UPDATE Flowers 
                SET flower_name=?, category_id=?, price=?, quantity_in_stock=?, description=?, color=?
                WHERE flower_id=?
            ''', (flower_name, category_id, price, quantity_in_stock, description, color, flower_id))
            conn.commit()
            flash(f'✅ แก้ไขดอกไม้ "{flower_name}" สำเร็จ!', 'success')
        except Exception as e:
            flash(f'❌ เกิดข้อผิดพลาด: {str(e)}', 'error')
        finally:
            conn.close()
        
        return redirect(url_for('index'))
    
    # GET request - show form with data
    cursor.execute('SELECT * FROM Categories ORDER BY category_name')
    categories = cursor.fetchall()
    conn.close()
    
    return render_template('index.html', 
                         flower=flower,
                         categories=categories,
                         page='edit_flower')

@app.route('/flower/delete/<int:flower_id>')
def delete_flower(flower_id):
    """Delete flower"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('SELECT flower_name FROM Flowers WHERE flower_id = ?', (flower_id,))
        flower = cursor.fetchone()
        
        if flower:
            cursor.execute('DELETE FROM Flowers WHERE flower_id = ?', (flower_id,))
            conn.commit()
            flash(f'✅ ลบดอกไม้ "{flower["flower_name"]}" สำเร็จ!', 'success')
        else:
            flash('❌ ไม่พบดอกไม้ที่ต้องการลบ', 'error')
    except Exception as e:
        flash(f'❌ เกิดข้อผิดพลาด: {str(e)}', 'error')
    finally:
        conn.close()
    
    return redirect(url_for('index'))

# ==================== CATEGORIES CRUD ====================

@app.route('/categories')
def categories():
    """Display all categories"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM Categories ORDER BY category_name')
    categories = cursor.fetchall()
    
    conn.close()
    return render_template('index.html', 
                         categories=categories,
                         page='categories')

@app.route('/category/add', methods=['GET', 'POST'])
def add_category():
    """Add new category"""
    if request.method == 'POST':
        category_name = request.form.get('category_name')
        description = request.form.get('description')
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO Categories (category_name, description)
                VALUES (?, ?)
            ''', (category_name, description))
            conn.commit()
            flash(f'✅ เพิ่มหมวดหมู่ "{category_name}" สำเร็จ!', 'success')
        except sqlite3.IntegrityError:
            flash(f'❌ หมวดหมู่ "{category_name}" มีอยู่แล้ว', 'error')
        except Exception as e:
            flash(f'❌ เกิดข้อผิดพลาด: {str(e)}', 'error')
        finally:
            conn.close()
        
        return redirect(url_for('categories'))
    
    return render_template('index.html', page='add_category')

@app.route('/category/edit/<int:category_id>', methods=['GET', 'POST'])
def edit_category(category_id):
    """Edit category"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM Categories WHERE category_id = ?', (category_id,))
    category = cursor.fetchone()
    
    if not category:
        flash('❌ ไม่พบหมวดหมู่ที่ต้องการแก้ไข', 'error')
        conn.close()
        return redirect(url_for('categories'))
    
    if request.method == 'POST':
        category_name = request.form.get('category_name')
        description = request.form.get('description')
        
        try:
            cursor.execute('''
                UPDATE Categories 
                SET category_name=?, description=?
                WHERE category_id=?
            ''', (category_name, description, category_id))
            conn.commit()
            flash(f'✅ แก้ไขหมวดหมู่ "{category_name}" สำเร็จ!', 'success')
        except sqlite3.IntegrityError:
            flash(f'❌ หมวดหมู่ "{category_name}" มีอยู่แล้ว', 'error')
        except Exception as e:
            flash(f'❌ เกิดข้อผิดพลาด: {str(e)}', 'error')
        finally:
            conn.close()
        
        return redirect(url_for('categories'))
    
    conn.close()
    return render_template('index.html', 
                         category=category,
                         page='edit_category')

@app.route('/category/delete/<int:category_id>')
def delete_category(category_id):
    """Delete category"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        cursor.execute('SELECT category_name FROM Categories WHERE category_id = ?', (category_id,))
        category = cursor.fetchone()
        
        if category:
            # Check if category has flowers
            cursor.execute('SELECT COUNT(*) FROM Flowers WHERE category_id = ?', (category_id,))
            count = cursor.fetchone()[0]
            
            if count > 0:
                flash(f'❌ ไม่สามารถลบหมวดหมู่ "{category["category_name"]}" ที่ยังมีดอกไม้อยู่ได้', 'error')
            else:
                cursor.execute('DELETE FROM Categories WHERE category_id = ?', (category_id,))
                conn.commit()
                flash(f'✅ ลบหมวดหมู่ "{category["category_name"]}" สำเร็จ!', 'success')
        else:
            flash('❌ ไม่พบหมวดหมู่ที่ต้องการลบ', 'error')
    except Exception as e:
        flash(f'❌ เกิดข้อผิดพลาด: {str(e)}', 'error')
    finally:
        conn.close()
    
    return redirect(url_for('categories'))

# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def page_not_found(error):
    return render_template('index.html', page='404'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('index.html', page='500'), 500

if __name__ == '__main__':
    app.run(debug=True)
