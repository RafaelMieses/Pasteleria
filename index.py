import tkinter as tk
from tkinter import ttk, messagebox

# --- PALETA DE COLORES Y TIPOGRAFÍAS (Inspirado en tu CSS) ---
C_CREAM = "#faf6f3"
C_ROSE = "#f2d6d0"
C_BLUSH = "#e8b4a8"
C_DUSTY = "#c8877a"
C_DEEP = "#8b4a3f"
C_DARK = "#2d1a17"
C_MUTED = "#9a7a76"
C_WHITE = "#ffffff"

# Fuentes base (usamos fallbacks que existen en casi todos los SO)
F_TITLE = ("Georgia", 36, "italic")
F_SUBTITLE = ("Georgia", 20)
F_HEADING = ("Georgia", 16)
F_BODY = ("Helvetica", 11)
F_SMALL = ("Helvetica", 10)
F_BTN = ("Helvetica", 11, "bold")

PRODUCTS = [
    {"id": 1, "name": "Pastel de Chocolate", "emoji": "🍫", "price": 500, "desc": "Bizcocho húmedo con ganache"},
    {"id": 2, "name": "Cheesecake", "emoji": "🧁", "price": 650, "desc": "Cremoso con base de galleta"},
    {"id": 3, "name": "Donas Glaseadas", "emoji": "🍩", "price": 100, "desc": "Suaves con glaseado colorido"},
    {"id": 4, "name": "Macarons", "emoji": "🎀", "price": 350, "desc": "Franceses, sabores variados"},
    {"id": 5, "name": "Torta de Fresas", "emoji": "🍓", "price": 580, "desc": "Con crema batida y fresas frescas"},
    {"id": 6, "name": "Croissant", "emoji": "🥐", "price": 120, "desc": "Mantequilla francesa, hojaldrado"},
    {"id": 7, "name": "Tiramisú", "emoji": "☕", "price": 430, "desc": "Mascarpone y café espresso"},
    {"id": 8, "name": "Red Velvet", "emoji": "❤️", "price": 520, "desc": "Con frosting de queso crema"},
]

class SweetShopApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SweetShop — Pastelería Artesanal")
        self.root.geometry("900x700")
        self.root.configure(bg=C_CREAM)
        
        # Estado de la aplicación
        self.cart = {} # Formato: {product_id: {product_dict, qty}}
        self.frames = {}
        
        # Contenedor principal
        self.container = tk.Frame(self.root, bg=C_CREAM)
        self.container.pack(fill="both", expand=True)
        
        self._init_screens()
        self.show_screen("splash")

    # --- NAVEGACIÓN ---
    def show_screen(self, screen_name):
        for frame in self.frames.values():
            frame.pack_forget()
        
        # Acciones dinámicas al entrar a ciertas pantallas
        if screen_name == "carrito":
            self._render_cart_items()
        elif screen_name == "buscar":
            self.search_entry.delete(0, tk.END)
            self._do_search()
            
        self.frames[screen_name].pack(fill="both", expand=True)
        self._update_headers()

    # --- COMPONENTES VISUALES REUTILIZABLES ---
    def create_button(self, parent, text, command, bg_color=C_BLUSH, fg_color=C_DARK, width=20):
        btn = tk.Button(parent, text=text, command=command, bg=bg_color, fg=fg_color,
                        font=F_BTN, relief="flat", activebackground=C_DUSTY, 
                        activeforeground=C_DARK, cursor="hand2", width=width, pady=10)
        return btn

    def create_header(self, parent, title, subtitle):
        header_frame = tk.Frame(parent, bg=C_CREAM, pady=20)
        tk.Label(header_frame, text=title, font=F_SUBTITLE, fg=C_DEEP, bg=C_CREAM).pack()
        tk.Label(header_frame, text=subtitle, font=F_SMALL, fg=C_MUTED, bg=C_CREAM).pack()
        return header_frame

    def create_navbar(self, parent):
        nav = tk.Frame(parent, bg=C_WHITE, pady=15, padx=30)
        
        brand = tk.Label(nav, text="🎂 SweetShop", font=("Georgia", 16, "bold"), fg=C_DEEP, bg=C_WHITE, cursor="hand2")
        brand.pack(side="left")
        brand.bind("<Button-1>", lambda e: self.show_screen("menu"))
        
        cart_btn = tk.Button(nav, text="🛒 Carrito (0)", command=lambda: self.show_screen("carrito"),
                             bg=C_BLUSH, fg=C_DARK, font=F_BODY, relief="flat", padx=15, pady=5, cursor="hand2")
        cart_btn.pack(side="right")
        
        # Retornamos el botón del carrito para actualizarlo luego
        return nav, cart_btn

    # --- CONSTRUCCIÓN DE PANTALLAS ---
    def _init_screens(self):
        # Debe existir antes de _build_*: cada navbar hace append al botón del carrito
        self.cart_buttons = []

        self.frames["splash"] = self._build_splash()
        self.frames["menu"] = self._build_menu()
        self.frames["productos"] = self._build_productos()
        self.frames["pedido"] = self._build_pedido()
        self.frames["buscar"] = self._build_buscar()
        self.frames["carrito"] = self._build_carrito()

    def _build_splash(self):
        f = tk.Frame(self.container, bg=C_ROSE)
        
        inner = tk.Frame(f, bg=C_ROSE)
        inner.place(relx=0.5, rely=0.5, anchor="center")
        
        tk.Label(inner, text="🎂", font=("Helvetica", 64), bg=C_ROSE).pack(pady=(0, 10))
        tk.Label(inner, text="SweetShop", font=F_TITLE, fg=C_DEEP, bg=C_ROSE).pack()
        tk.Label(inner, text="PASTELERÍA ARTESANAL", font=("Helvetica", 12, "bold"), fg=C_MUTED, bg=C_ROSE).pack(pady=5)
        tk.Label(inner, text="Bienvenido a la mejor pastelería online", font=("Georgia", 14, "italic"), fg=C_DUSTY, bg=C_ROSE).pack(pady=(0, 40))
        
        self.create_button(inner, "ENTRAR", lambda: self.show_screen("menu")).pack()
        return f

    def _build_menu(self):
        f = tk.Frame(self.container, bg=C_CREAM)
        nav, cart_btn = self.create_navbar(f)
        nav.pack(fill="x")
        self.cart_buttons.append(cart_btn)
        
        content = tk.Frame(f, bg=C_CREAM)
        content.pack(expand=True, fill="both", pady=40)
        
        self.create_header(content, "¿Qué deseas hoy?", "ELIGE UNA OPCIÓN PARA CONTINUAR").pack()
        
        grid_frame = tk.Frame(content, bg=C_CREAM)
        grid_frame.pack()
        
        opciones = [
            ("🍰 Ver Productos", "productos", 0, 0),
            ("✍️ Hacer Pedido", "pedido", 0, 1),
            ("🔍 Buscar", "buscar", 1, 0),
            ("🛒 Ver Carrito", "carrito", 1, 1),
        ]
        
        for text, screen, row, col in opciones:
            btn = self.create_button(grid_frame, text, lambda s=screen: self.show_screen(s), bg_color=C_WHITE)
            btn.grid(row=row, column=col, padx=15, pady=15, ipadx=10, ipady=10)
            
        btn_salir = self.create_button(grid_frame, "👋 Salir", lambda: self.show_screen("splash"), bg_color=C_ROSE)
        btn_salir.grid(row=2, column=0, columnspan=2, pady=20, ipadx=10, ipady=10)
        
        return f

    def _build_productos(self):
        f = tk.Frame(self.container, bg=C_CREAM)
        nav, cart_btn = self.create_navbar(f)
        nav.pack(fill="x")
        self.cart_buttons.append(cart_btn)
        
        # Botón volver
        tk.Button(f, text="← Volver", command=lambda: self.show_screen("menu"), bg=C_CREAM, fg=C_MUTED, font=F_BODY, relief="flat", cursor="hand2").pack(anchor="w", padx=30, pady=10)
        
        self.create_header(f, "Nuestros Productos", "ELABORADOS CON AMOR CADA DÍA").pack()
        
        # Usamos un Canvas para permitir Scroll si hay muchos productos
        canvas = tk.Canvas(f, bg=C_CREAM, highlightthickness=0)
        scrollbar = ttk.Scrollbar(f, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=C_CREAM)
        
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True, padx=30)
        scrollbar.pack(side="right", fill="y")
        
        # Grid de productos
        col_count = 0
        row_count = 0
        for p in PRODUCTS:
            card = tk.Frame(scrollable_frame, bg=C_WHITE, padx=20, pady=20, relief="solid", bd=0)
            card.grid(row=row_count, column=col_count, padx=15, pady=15, sticky="nsew")
            
            tk.Label(card, text=p['emoji'], font=("Helvetica", 36), bg=C_ROSE, width=5).pack(fill="x", pady=(0, 10))
            tk.Label(card, text=p['name'], font=F_HEADING, fg=C_DARK, bg=C_WHITE).pack()
            tk.Label(card, text=p['desc'], font=F_SMALL, fg=C_MUTED, bg=C_WHITE, wraplength=180, justify="center").pack(pady=5)
            tk.Label(card, text=f"RD${p['price']}", font=F_SUBTITLE, fg=C_DEEP, bg=C_WHITE).pack(pady=(10, 5))
            
            self.create_button(card, "Agregar al carrito", lambda prod=p: self.add_to_cart(prod, 1), width=15).pack()
            
            col_count += 1
            if col_count > 3:  # 4 columnas
                col_count = 0
                row_count += 1
                
        return f

    def _build_pedido(self):
        f = tk.Frame(self.container, bg=C_CREAM)
        nav, cart_btn = self.create_navbar(f)
        nav.pack(fill="x")
        self.cart_buttons.append(cart_btn)
        
        tk.Button(f, text="← Volver", command=lambda: self.show_screen("menu"), bg=C_CREAM, fg=C_MUTED, font=F_BODY, relief="flat", cursor="hand2").pack(anchor="w", padx=30, pady=10)
        
        self.create_header(f, "Hacer Pedido", "SELECCIONA Y AÑADE AL CARRITO").pack()
        
        form_frame = tk.Frame(f, bg=C_WHITE, padx=40, pady=40)
        form_frame.pack(pady=20)
        
        tk.Label(form_frame, text="PRODUCTO", font=F_SMALL, fg=C_MUTED, bg=C_WHITE).pack(anchor="w")
        
        # Combobox para productos
        product_names = [f"{p['emoji']} {p['name']} — RD${p['price']}" for p in PRODUCTS]
        self.combo_var = tk.StringVar()
        combo = ttk.Combobox(form_frame, textvariable=self.combo_var, values=product_names, state="readonly", font=F_BODY, width=35)
        combo.pack(pady=(5, 20), ipady=5)
        if product_names: combo.current(0)
        
        tk.Label(form_frame, text="CANTIDAD", font=F_SMALL, fg=C_MUTED, bg=C_WHITE).pack(anchor="w")
        self.spin_qty = tk.Spinbox(form_frame, from_=1, to=100, font=F_BODY, width=10)
        self.spin_qty.pack(anchor="w", pady=(5, 30), ipady=5)
        
        self.create_button(form_frame, "Añadir al Carrito", self._process_order_form, width=30).pack()
        
        return f

    def _build_buscar(self):
        f = tk.Frame(self.container, bg=C_CREAM)
        nav, cart_btn = self.create_navbar(f)
        nav.pack(fill="x")
        self.cart_buttons.append(cart_btn)
        
        tk.Button(f, text="← Volver", command=lambda: self.show_screen("menu"), bg=C_CREAM, fg=C_MUTED, font=F_BODY, relief="flat", cursor="hand2").pack(anchor="w", padx=30, pady=10)
        
        self.create_header(f, "Buscar Producto", "ENCUENTRA LO QUE SE TE ANTOJA").pack()
        
        # Buscador
        search_frame = tk.Frame(f, bg=C_CREAM)
        search_frame.pack(pady=10)
        
        self.search_entry = tk.Entry(search_frame, font=F_BODY, width=40, relief="solid", bd=1)
        self.search_entry.pack(ipady=8, padx=10)
        self.search_entry.bind("<KeyRelease>", lambda e: self._do_search())
        
        # Contenedor de resultados
        self.results_frame = tk.Frame(f, bg=C_CREAM)
        self.results_frame.pack(fill="both", expand=True, padx=40, pady=20)
        
        return f

    def _build_carrito(self):
        f = tk.Frame(self.container, bg=C_CREAM)
        nav, cart_btn = self.create_navbar(f)
        nav.pack(fill="x")
        self.cart_buttons.append(cart_btn)
        
        tk.Button(f, text="← Volver", command=lambda: self.show_screen("menu"), bg=C_CREAM, fg=C_MUTED, font=F_BODY, relief="flat", cursor="hand2").pack(anchor="w", padx=30, pady=10)
        
        self.create_header(f, "Mi Carrito", "RESUMEN DE TU PEDIDO").pack()
        
        self.cart_list_frame = tk.Frame(f, bg=C_CREAM)
        self.cart_list_frame.pack(fill="both", expand=True, padx=40)
        
        self.cart_total_frame = tk.Frame(f, bg=C_DEEP, pady=15, padx=20)
        self.lbl_total = tk.Label(self.cart_total_frame, text="Total: RD$0", font=("Georgia", 24), fg=C_WHITE, bg=C_DEEP)
        self.lbl_total.pack(side="right")
        
        return f

    # --- LÓGICA DE NEGOCIO ---
    def add_to_cart(self, product, qty):
        pid = product['id']
        if pid in self.cart:
            self.cart[pid]['qty'] += int(qty)
        else:
            self.cart[pid] = {'product': product, 'qty': int(qty)}
            
        self._update_headers()
        messagebox.showinfo("Éxito", f"{product['emoji']} {product['name']} añadido al carrito.")

    def remove_from_cart(self, pid):
        if pid in self.cart:
            del self.cart[pid]
            self._update_headers()
            self._render_cart_items() # Recargar vista del carrito

    def _process_order_form(self):
        index = self.combo_var.get()
        if not index: return
        
        # Extraer el nombre del string del combobox para buscar el producto
        prod_name = index.split(" — ")[0].split(" ", 1)[1]
        product = next((p for p in PRODUCTS if p['name'] == prod_name), None)
        qty = self.spin_qty.get()
        
        if product and qty.isdigit():
            self.add_to_cart(product, qty)
            self.spin_qty.delete(0, tk.END)
            self.spin_qty.insert(0, "1")

    def _do_search(self):
        query = self.search_entry.get().lower().strip()
        
        # Limpiar resultados anteriores
        for widget in self.results_frame.winfo_children():
            widget.destroy()
            
        if not query: return
        
        results = [p for p in PRODUCTS if query in p['name'].lower() or query in p['desc'].lower()]
        
        if not results:
            tk.Label(self.results_frame, text="🔍\nSin resultados", font=F_SUBTITLE, fg=C_MUTED, bg=C_CREAM).pack(pady=40)
            return
            
        for p in results:
            item = tk.Frame(self.results_frame, bg=C_WHITE, pady=10, padx=20)
            item.pack(fill="x", pady=5)
            
            tk.Label(item, text=p['emoji'], font=("Helvetica", 20), bg=C_WHITE).pack(side="left", padx=(0, 15))
            
            info = tk.Frame(item, bg=C_WHITE)
            info.pack(side="left", fill="x", expand=True)
            tk.Label(info, text=p['name'], font=F_HEADING, fg=C_DARK, bg=C_WHITE, anchor="w").pack(fill="x")
            tk.Label(info, text=p['desc'], font=F_SMALL, fg=C_MUTED, bg=C_WHITE, anchor="w").pack(fill="x")
            
            tk.Label(item, text=f"RD${p['price']}", font=F_HEADING, fg=C_DEEP, bg=C_WHITE).pack(side="left", padx=20)
            self.create_button(item, "+", lambda prod=p: self.add_to_cart(prod, 1), width=3).pack(side="right")

    def _render_cart_items(self):
        # Limpiar lista actual
        for widget in self.cart_list_frame.winfo_children():
            widget.destroy()
            
        if not self.cart:
            tk.Label(self.cart_list_frame, text="🛒\nTu carrito está vacío", font=F_SUBTITLE, fg=C_MUTED, bg=C_CREAM).pack(pady=40)
            self.cart_total_frame.pack_forget()
            return
            
        total = 0
        for pid, item in self.cart.items():
            p = item['product']
            qty = item['qty']
            subtotal = p['price'] * qty
            total += subtotal
            
            row = tk.Frame(self.cart_list_frame, bg=C_WHITE, pady=15, padx=20)
            row.pack(fill="x", pady=5)
            
            tk.Label(row, text=p['emoji'], font=("Helvetica", 16), bg=C_WHITE).pack(side="left", padx=(0, 10))
            tk.Label(row, text=p['name'], font=F_HEADING, fg=C_DARK, bg=C_WHITE).pack(side="left")
            tk.Label(row, text=f"x{qty}", font=F_BODY, fg=C_MUTED, bg=C_WHITE).pack(side="left", padx=10)
            
            tk.Label(row, text=f"RD${subtotal}", font=F_HEADING, fg=C_DEEP, bg=C_WHITE).pack(side="left", expand=True, anchor="e", padx=20)
            
            btn_remove = tk.Button(row, text="✕ Quitar", command=lambda id=pid: self.remove_from_cart(id),
                                   bg=C_ROSE, fg=C_DARK, font=F_SMALL, relief="flat", cursor="hand2", padx=10)
            btn_remove.pack(side="right")
            
        self.lbl_total.config(text=f"Total a pagar: RD${total}")
        self.cart_total_frame.pack(fill="x", padx=40, pady=20, side="bottom")

    def _update_headers(self):
        total_items = sum(item['qty'] for item in self.cart.values())
        for btn in self.cart_buttons:
            btn.config(text=f"🛒 Carrito ({total_items})")

if __name__ == "__main__":
    # Necesario para que la interfaz se vea más nítida en pantallas modernas (Windows)
    try:
        from ctypes import windll
        windll.shcore.SetProcessDpiAwareness(1)
    except:
        pass

    root = tk.Tk()
    app = SweetShopApp(root)
    root.mainloop()