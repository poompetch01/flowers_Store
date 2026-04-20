# 🌸 Poompetch-Flower - Flask Web Application
## ระบบจัดการร้านขายดอกไม้

---

## ✅ สิ่งที่ได้สร้างเสร็จแล้ว

### 1. **app.py** - Flask Backend (ทั้งหมดในไฟล์เดียว)
ประกอบด้วย 16 Routes ครอบคลุม CRUD ทั้งหมด:

#### 🏠 หน้าแรก
- `GET /` - แสดงสินค้าทั้งหมดแบบ Thumbnail Card

#### 🌸 ดอกไม้ (Flowers) - CRUD
- `GET /flower/add` - แสดงฟอร์มเพิ่มดอกไม้
- `POST /flower/add` - บันทึกดอกไม้ใหม่
- `GET /flower/edit/<id>` - แสดงฟอร์มแก้ไข
- `POST /flower/edit/<id>` - บันทึกการแก้ไข
- `GET /flower/delete/<id>` - ลบดอกไม้

#### 📂 หมวดหมู่ (Categories) - CRUD
- `GET /categories` - แสดงหมวดหมู่ทั้งหมด
- `GET /category/add` - แสดงฟอร์มเพิ่มหมวดหมู่
- `POST /category/add` - บันทึกหมวดหมู่ใหม่
- `GET /category/edit/<id>` - แสดงฟอร์มแก้ไข
- `POST /category/edit/<id>` - บันทึกการแก้ไข
- `GET /category/delete/<id>` - ลบหมวดหมู่ (ต้องไม่มีดอกไม้)

#### ⚠️ Error Handlers
- `404` - Page Not Found
- `500` - Internal Server Error

---

### 2. **templates/index.html** - Frontend (Dynamic Template)
ใช้ Tailwind CSS + เทมเพลต Jinja2 ใน Themium Purple & Orange

#### 📋 ส่วนต่างๆ ของหน้า:

##### Header Navigation
- Logo + ชื่อร้าน
- Menu สำหรับ: หน้าแรก, หมวดหมู่, เพิ่มดอกไม้
- Responsive สำหรับมือถือ

##### Flash Messages
- แสดง Success/Error ตามสีเขียว/แดง

##### Main Content (Dynamic)
ตามค่า `page` variable:

1. **page='home'** - หน้าแรก
   - Responsive grid 1-4 columns
   - Thumbnail cards แบบสวย
   - แสดง: ชื่อ, หมวดหมู่, ราคา, สี, จำนวน
   - ปุ่ม: แก้ไข, ลบ

2. **page='add_flower'** - ฟอร์มเพิ่มดอกไม้
   - ฟิลด์: ชื่อ, หมวดหมู่, ราคา, จำนวน, สี, รายละเอียด
   - ปุ่ม: บันทึก, กลับหน้าหลัก

3. **page='edit_flower'** - ฟอร์มแก้ไขดอกไม้
   - โหลดข้อมูลเดิมลงในฟิลด์

4. **page='categories'** - หน้าจัดการหมวดหมู่
   - แสดงหมวดหมู่ทั้งหมด
   - แสดงรายละเอียดและวันที่สร้าง
   - ปุ่ม: เพิ่มหมวดหมู่

5. **page='add_category'** - ฟอร์มเพิ่มหมวดหมู่
   - ฟิลด์: ชื่อ, รายละเอียด

6. **page='edit_category'** - ฟอร์มแก้ไขหมวดหมู่

7. **page='404'** - Error 404

8. **page='500'** - Error 500

##### Footer
- ข้อมูลร้าน
- ครัดิต

---

## 🎨 Design Features

### สีธีม Purple & Orange
- **Primary Purple**: #7c3aed
- **Secondary Orange**: #f97316
- Gradient header: Purple → Orange (135°)

### Responsive Design
- 📱 Mobile: 1 column
- 💻 Tablet: 2 columns
- 🖥️ Desktop: 3 columns
- 4K: 4 columns

### Interactive Elements
- Card hover effect (translateY -5px)
- Button gradient hover
- Smooth transitions
- Tailwind CSS utility classes

---

## 🗄️ Database Structure

### flowers_store.db

#### ตาราง: Categories
```sql
CREATE TABLE Categories (
    category_id INTEGER PRIMARY KEY,
    category_name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

#### ตาราง: Flowers
```sql
CREATE TABLE Flowers (
    flower_id INTEGER PRIMARY KEY,
    flower_name VARCHAR(150) NOT NULL,
    category_id INTEGER NOT NULL FOREIGN KEY → Categories,
    price DECIMAL(10, 2) NOT NULL,
    quantity_in_stock INTEGER DEFAULT 0,
    description TEXT,
    color VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

#### ข้อมูลตัวอย่าง
- **Categories**: Rose, Tulip, Sunflower, Lily, Daisy
- **Flowers**: 5 ดอก พร้อมราคา สี จำนวน

---

## 🚀 วิธีรัน

### 1. Install Dependencies
```bash
pip install flask
```

### 2. Run Application
```bash
python app.py
```

### 3. เปิดบราวเซอร์
```
http://127.0.0.1:5000
```

---

## ✨ Features ที่ทำสำเร็จ

✅ **Database Connection** - os.path ทำให้รันได้ทั้ง Windows และ PythonAnywhere  
✅ **CRUD Operations** - เพิ่ม แสดง แก้ไข ลบ ทั้ง Flowers และ Categories  
✅ **Foreign Key** - category_id เชื่อมต่อระหว่างตาราง  
✅ **Responsive Design** - Tailwind CSS รองรับทุกขนาดจอ  
✅ **Purple & Orange Theme** - ธีมเก๋ไก่ที่ทันสมัย  
✅ **Thumbnail Cards** - ดีไซน์สวยงามสำหรับแสดงสินค้า  
✅ **Back to Home** - ทุกหน้ามี Navigation กลับหน้าแรก  
✅ **Single File Templates** - ทั้งหมดในไฟล์เดียว  
✅ **Flash Messages** - แจ้งเตือน Success/Error  
✅ **Error Handlers** - 404 และ 500 pages  

---

## 📁 File Structure
```
flowers_Store/
├── app.py                      (Flask Backend)
├── flowers_store.db           (SQLite Database)
├── create_database.py         (Database Generator)
└── templates/
    └── index.html             (Frontend Template)
```

---

## 🔑 Key Technical Details

- **Framework**: Flask 3.1.3
- **Template Engine**: Jinja2
- **Database**: SQLite3
- **CSS Framework**: Tailwind CSS 4 (CDN)
- **Database Path**: `os.path.join(BASE_DIR, 'flowers_store.db')`
  - ✅ Windows: `d:\1680705017\week13\flowers_Store\flowers_store.db`
  - ✅ PythonAnywhere: `~/flowers_store.db`

---

## 💡 Notes

- **Development Mode**: `debug=True` สำหรับการพัฒนา
- **Session Management**: ใช้ `secret_key` สำหรับ flash messages
- **Form Validation**: ตรวจสอบ required fields ในระดับ HTML
- **Database Error Handling**: Catch exceptions สำหรับ IntegrityError
- **Category Deletion**: ป้องกันการลบหมวดหมู่ที่มีดอกไม้

---

**ทำเมื่อ**: 20 เมษายน 2568  
**ความพร้อมใช้งาน**: 100% พร้อมใช้ทันที ✅

