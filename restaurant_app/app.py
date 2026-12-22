from flask import Flask, render_template, request, redirect
import sqlite3
import os

base_dir = os.path.abspath(os.path.dirname(__file__))
db_path = os.path.join(base_dir, 'database.db')

app = Flask(__name__)


def get_db_connection():
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_db_connection()

    conn.execute('''
    CREATE TABLE IF NOT EXISTS items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        category TEXT,
        price INTEGER,
        image_path TEXT,
        description TEXT
    )
    ''')

    conn.execute('''
    CREATE TABLE IF NOT EXISTS reservations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        restaurant_name TEXT,
        name TEXT,
        date TEXT,
        time TEXT,
        guests INTEGER
    )
    ''')

    conn.execute('''
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item_name TEXT,
        restaurant_name TEXT,
        quantity INTEGER,
        address TEXT,
        payment TEXT
    )
    ''')

    conn.commit()
    conn.close()


def insert_data():
    conn = get_db_connection()
    count = conn.execute('SELECT COUNT(*) FROM items').fetchone()[0]
    if count == 0:
        for item in items:
            conn.execute('''
            INSERT INTO items (name, category, price, image_path, description)
            VALUES (?, ?, ?, ?, ?)
            ''', (
                item['name'],
                item['category'],
                item['price'],
                item['image_path'],
                item['description']
            ))
        conn.commit()
    conn.close()


def get_unique_restaurants():
    unique_restaurants = []
    seen_names = set()
    for res_list in restaurants_data.values():
        for res in res_list:
            if res['name'] not in seen_names:
                seen_names.add(res['name'])
                unique_restaurants.append(res)
    return unique_restaurants


# 1. Items List
items = [
    {"id": 1, "name": "Chicken Biryani", "category": "Main Course", "price": 250, "image_path": "chicken.jpg", "description": "Fragrant basmati rice slow-cooked with spiced chicken and traditional dum masala."},
    {"id": 2, "name": "Pizza", "category": "Fast Food", "price": 400, "image_path": "pizza.webp", "description": "Stone-baked crust loaded with rich tomato sauce, mozzarella, and herbs."},
    {"id": 3, "name": "Mutton Biryani", "category": "Main Course", "price": 320, "image_path": "mutton.jpg", "description": "Tender slow-braised mutton layered with aromatic Seeraga Samba rice."},
    {"id": 4, "name": "Chicken Lollipop", "category": "Fast Food", "price": 200, "image_path": "lollipop.jpg", "description": "Crispy spiced chicken drumettes tossed in a tangy house glaze."},
    {"id": 5, "name": "Burger", "category": "Fast Food", "price": 250, "image_path": "burger.jpg", "description": "Juicy grilled patty layered with melted cheese, crisp greens, and sauce."},
    {"id": 6, "name": "Idly", "category": "Main Course", "price": 100, "image_path": "idly.jpg", "description": "Soft, fluffy steamed rice cakes served with fresh coconut chutney and sambar."},
    {"id": 7, "name": "Dosa", "category": "Main Course", "price": 100, "image_path": "dosa.jpg", "description": "Golden, crisp fermented rice-and-lentil crepe crafted to order."},
    {"id": 8, "name": "Pongal & Vadai", "category": "Main Course", "price": 80, "image_path": "pongal.jpg", "description": "Comforting pepper-ghee pongal paired with crispy medu vadai."},
    {"id": 9, "name": "Veg Meals", "category": "Main Course", "price": 150, "image_path": "veg.jpg", "description": "Wholesome traditional South Indian plant-based thali with seasonal sides."},
    {"id": 10, "name": "Ice Cream", "category": "Creamy Snacks", "price": 120, "image_path": "icecream.jpg", "description": "Rich, velvety scoops crafted for a refreshing sweet finish."},
    {"id": 11, "name": "Tea & Coffee", "category": "Snacks", "price": 50, "image_path": "tea.jpg", "description": "Freshly brewed filter coffee and aromatic spiced masala tea."}
]

# 2. Restaurants Data
restaurants_data = {
    1: [{"name": "Thalappakatti", "rating": 4.5, "time": "30 mins", "location": "Ambur"}, {"name": "A2B Bhavan", "rating": 4.2, "time": "25 mins", "location": "Vellore"}, {"name": "SS Hyderabad", "rating": 4.8, "time": "40 mins", "location": "Ambur"}],
    2: [{"name": "Domino's", "rating": 4.1, "time": "20 mins", "location": "Vaniyambadi"}, {"name": "Pizza Hut", "rating": 3.9, "time": "35 mins", "location": "Ponneri"}],
    3: [{"name": "Taj", "rating": 4.5, "time": "30 mins", "location": "Vaniyambadi"}, {"name": "A2D Bhavan", "rating": 4.2, "time": "25 mins", "location": "Ambur"}, {"name": "SS Vaniyambadi", "rating": 4.8, "time": "40 mins", "location": "Vaniyambadi"}],
    4: [{"name": "Kaja", "rating": 4.5, "time": "30 mins", "location": "Vaniyambadi"}, {"name": "Hotel Bhavan", "rating": 4.2, "time": "25 mins", "location": "Tirupattur"}, {"name": "SS Hyderabad", "rating": 4.8, "time": "40 mins", "location": "Ambur"}],
    5: [{"name": "McDonald's", "rating": 4.5, "time": "30 mins", "location": "Ambur"}, {"name": "Burger King", "rating": 4.2, "time": "25 mins", "location": "Vellore"}, {"name": "Wendy's", "rating": 4.8, "time": "40 mins", "location": "Tirupattur"}],
    6: [{"name": "Vadamalai Bhavan", "rating": 4.8, "time": "30 mins", "location": "Tirupattur"}, {"name": "Sri Sai Bhavan", "rating": 4.7, "time": "25 mins", "location": "Ambur"}, {"name": "Sri Srinivan", "rating": 4.2, "time": "40 mins", "location": "Ponneri"}],
    7: [{"name": "The Aroma", "rating": 4.6, "time": "30 mins", "location": "Ambur"}, {"name": "Ahmedia", "rating": 3.2, "time": "25 mins", "location": "Vaniyambadi"}, {"name": "Ashok Bhavan", "rating": 4.8, "time": "40 mins", "location": "Vaniyambadi"}],
    8: [{"name": "Saravana Bhavan", "rating": 4.9, "time": "30 mins", "location": "Vaniyambadi"}, {"name": "Ananda Bhavan", "rating": 4.2, "time": "25 mins", "location": "Ambur"}, {"name": "Murugan Hotel", "rating": 3.8, "time": "40 mins", "location": "Ponneri"}],
    9: [{"name": "Sai Bhavan", "rating": 4.7, "time": "30 mins", "location": "Ambur"}, {"name": "Vadamalai Bhavan", "rating": 4.2, "time": "25 mins", "location": "Tirupattur"}, {"name": "Hotel Ananda", "rating": 3.8, "time": "40 mins", "location": "Vellore"}],
    10: [{"name": "The Creamery", "rating": 4.5, "time": "30 mins", "location": "Ambur"}, {"name": "Baskin-Robbins", "rating": 4.2, "time": "25 mins", "location": "Tirupattur"}, {"name": "Arun", "rating": 4.8, "time": "40 mins", "location": "Vaniyambadi"}],
    11: [{"name": "Tea Time", "rating": 4.5, "time": "30 mins", "location": "Vaniyambadi"}, {"name": "Chai Point", "rating": 4.2, "time": "25 mins", "location": "Ambur"}, {"name": "Karuppatti Coffee", "rating": 4.8, "time": "40 mins", "location": "Vellore"}]
}


@app.route('/')
def home():
    featured_items = [items[0], items[2], items[6]]
    partner_count = len(get_unique_restaurants())
    return render_template(
        'index.html',
        featured_items=featured_items,
        total_items=len(items),
        partner_count=partner_count
    )


@app.route('/menu')
def menu():
    query = request.args.get('q', '').strip()
    selected_category = request.args.get('category', '').strip()
    categories = sorted({item['category'] for item in items})

    filtered_items = items
    if selected_category:
        filtered_items = [
            item for item in filtered_items
            if item['category'].lower() == selected_category.lower()
        ]
    if query:
        q_lower = query.lower()
        filtered_items = [
            item for item in filtered_items
            if q_lower in item['name'].lower()
            or q_lower in item['category'].lower()
            or q_lower in item['description'].lower()
        ]

    return render_template(
        'menu.html',
        items=filtered_items,
        categories=categories,
        selected_category=selected_category,
        search_query=query
    )


@app.route('/item/<int:item_id>')
def item_detail(item_id):
    selected_item = next((item for item in items if item['id'] == item_id), None)
    if selected_item is None:
        return render_template('item_detail.html', item=None, restaurants=[]), 404
    available_restaurants = restaurants_data.get(item_id, [])
    return render_template('item_detail.html', item=selected_item, restaurants=available_restaurants)


@app.route('/place_order/<string:item_name>/<string:res_name>')
def place_order(item_name, res_name):
    matched_item = next((item for item in items if item['name'].lower() == item_name.lower()), None)
    unit_price = matched_item['price'] if matched_item else None
    return render_template(
        'order.html',
        item_name=item_name,
        res_name=res_name,
        unit_price=unit_price
    )


@app.route('/confirm_order', methods=['POST'])
def confirm_order():
    item_name = request.form.get('item_name', '').strip()
    res_name = request.form.get('res_name', '').strip()
    quantity = request.form.get('quantity', '1').strip()
    address = request.form.get('address', '').strip()
    payment = request.form.get('payment', '').strip()

    try:
        qty_int = max(1, int(quantity))
    except ValueError:
        qty_int = 1

    conn = get_db_connection()
    conn.execute("""
    INSERT INTO orders
    (item_name, restaurant_name, quantity, address, payment)
    VALUES (?, ?, ?, ?, ?)
    """, (item_name, res_name, qty_int, address, payment))
    conn.commit()
    conn.close()

    return render_template(
        'order_success.html',
        item_name=item_name,
        res_name=res_name,
        quantity=qty_int,
        address=address,
        payment=payment
    )


@app.route('/about')
def about():
    return render_template('about.html', partner_count=len(get_unique_restaurants()), total_items=len(items))


@app.route('/contact')
def contact():
    return render_template('contact.html')


@app.route('/admin')
def admin_dashboard():
    conn = get_db_connection()
    orders_count = conn.execute('SELECT COUNT(*) FROM orders').fetchone()[0]
    reservations_count = conn.execute('SELECT COUNT(*) FROM reservations').fetchone()[0]
    conn.close()

    stats = {
        "restaurants_data_count": len(get_unique_restaurants()),
        "menu_items_count": len(items),
        "orders_count": orders_count,
        "reservations_count": reservations_count
    }

    return render_template('admin.html', stats=stats)


@app.route('/admin/reservations')
def admin_reservations():
    conn = get_db_connection()
    all_bookings = conn.execute('SELECT * FROM reservations ORDER BY id DESC').fetchall()
    conn.close()
    return render_template('admin_reservations.html', bookings=all_bookings)


@app.route('/delete_reservation/<int:id>', methods=['POST'])
def delete_reservation(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM reservations WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect('/admin/reservations')


@app.route('/admin/orders')
def admin_orders():
    conn = get_db_connection()
    all_orders = conn.execute('SELECT * FROM orders ORDER BY id DESC').fetchall()
    conn.close()
    return render_template('admin_orders.html', orders=all_orders)


@app.route('/delete_order/<int:id>', methods=['POST'])
def delete_order(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM orders WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect('/admin/orders')


@app.route('/select_restaurant')
def select_restaurant():
    return render_template('restaurants.html', restaurants=get_unique_restaurants())


@app.route('/reservation', methods=['GET', 'POST'])
def reservation():
    if request.method == 'POST':
        restaurant_name = request.form.get('restaurant_name', '').strip()
        name = request.form.get('name', '').strip()
        date = request.form.get('date', '').strip()
        time = request.form.get('time', '').strip()
        guests = request.form.get('guests', '2').strip()

        try:
            guests_int = max(1, min(10, int(guests)))
        except ValueError:
            guests_int = 2

        conn = get_db_connection()
        conn.execute("""
        INSERT INTO reservations
        (restaurant_name, name, date, time, guests)
        VALUES (?, ?, ?, ?, ?)
        """, (restaurant_name, name, date, time, guests_int))
        conn.commit()
        conn.close()

        return render_template(
            'booking_success.html',
            restaurant_name=restaurant_name,
            name=name,
            date=date,
            time=time,
            guests=guests_int
        )

    selected_restaurant = request.args.get('restaurant', '').strip()
    return render_template('reservation.html', restaurant_name=selected_restaurant)


if __name__ == '__main__':
    create_table()
    insert_data()
    app.run(debug=True)
