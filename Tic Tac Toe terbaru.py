import tkinter as tk
from tkinter import messagebox, font
import random
import math
import copy

class TicTacToe4x4:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe 4x4")
        self.root.configure(bg='#2C3E50')
        
        # Make window resizable with minimum size
        self.root.minsize(600, 750)
        self.root.geometry("700x850")
        
        # Game variables
        self.board = [['' for _ in range(4)] for _ in range(4)]
        self.current_player = 'X'
        self.game_mode = None
        self.buttons = [[None for _ in range(4)] for _ in range(4)]
        self.game_active = False
        
        # Score tracking
        self.player_score = 0
        self.ai_score = 0
        
        # AI settings
        self.ai_algorithm = tk.StringVar(value='minimax')
        self.ai_difficulty = tk.StringVar(value='medium')
        
        # Colors - Modern gradient-inspired palette
        self.bg_color = '#1a1f2e'
        self.secondary_bg = '#2C3E50'
        self.btn_color = '#ECF0F1'
        self.x_color = '#3498DB'
        self.o_color = '#E74C3C'
        self.win_color = '#F39C12'
        
        # Bind resize event
        self.root.bind('<Configure>', self.on_resize)
        
        self.create_splash_screen()
        
    def on_resize(self, event):
        """Handle window resize events"""
        pass  # Can be used for dynamic scaling if needed
        
    def create_splash_screen(self):
        """Create splash screen with animation"""
        self.clear_window()
        
        splash_frame = tk.Frame(self.root, bg='#0f1419')
        splash_frame.pack(expand=True, fill='both')
        
        # Animated gradient effect with canvas
        canvas = tk.Canvas(splash_frame, bg='#0f1419', highlightthickness=0)
        canvas.pack(expand=True, fill='both')
        
        # Center content frame
        content_frame = tk.Frame(canvas, bg='#0f1419')
        canvas.create_window(0, 0, window=content_frame, anchor='center')
        
        # Main title with large font
        title_font = font.Font(family='Arial', size=56, weight='bold')
        self.splash_title = tk.Label(content_frame, text="TIC-TAC-TOE", 
                                     font=title_font, bg='#0f1419', fg='#ECF0F1')
        self.splash_title.pack(pady=(100, 10))
        
        # 4x4 subtitle with glow effect
        subtitle_font = font.Font(family='Arial', size=38, weight='bold')
        self.splash_subtitle = tk.Label(content_frame, text="4×4", 
                                        font=subtitle_font, bg='#0f1419', fg='#3498DB')
        self.splash_subtitle.pack(pady=10)
        
        # Tagline
        tagline_font = font.Font(family='Arial', size=14, slant='italic')
        tagline = tk.Label(content_frame, text="Next Level Strategy Game", 
                          font=tagline_font, bg='#0f1419', fg='#95A5A6')
        tagline.pack(pady=15)
        
        # Animated grid preview
        grid_frame = tk.Frame(content_frame, bg='#0f1419')
        grid_frame.pack(pady=40)
        
        self.splash_cells = []
        for i in range(4):
            row_cells = []
            for j in range(4):
                cell = tk.Label(grid_frame, text='', width=4, height=2,
                              bg='#1e2836', relief='flat', bd=0,
                              font=font.Font(family='Arial', size=16, weight='bold'))
                cell.grid(row=i, column=j, padx=4, pady=4)
                row_cells.append(cell)
            self.splash_cells.append(row_cells)
        
        # Loading text with animation
        loading_font = font.Font(family='Arial', size=16)
        self.loading_label = tk.Label(content_frame, text="Loading", 
                                      font=loading_font, bg='#0f1419', fg='#3498DB')
        self.loading_label.pack(pady=30)
        
        # Progress bar effect
        progress_frame = tk.Frame(content_frame, bg='#2C3E50', height=4)
        progress_frame.pack(fill='x', padx=100, pady=10)
        
        self.progress_bar = tk.Frame(progress_frame, bg='#3498DB', height=4)
        self.progress_bar.place(x=0, y=0, relwidth=0)
        
        # Version/Credit with icons
        bottom_frame = tk.Frame(content_frame, bg='#0f1419')
        bottom_frame.pack(side='bottom', pady=30)
        
        credit_font = font.Font(family='Arial', size=11)
        credit_label = tk.Label(bottom_frame, text="⚡ v2.0 - Smart AI Edition", 
                               font=credit_font, bg='#0f1419', fg='#7F8C8D')
        credit_label.pack()
        
        features_font = font.Font(family='Arial', size=9)
        features = tk.Label(bottom_frame, text="Minimax • Alpha-Beta Pruning • Monte Carlo • Advanced Strategy", 
                           font=features_font, bg='#0f1419', fg='#5a6a7a')
        features.pack(pady=5)
        
        # Center the content frame
        def center_content(e=None):
            canvas.update_idletasks()
            x = canvas.winfo_width() // 2
            y = canvas.winfo_height() // 2
            canvas.coords(canvas.find_all()[0], x, y)
        
        canvas.bind('<Configure>', center_content)
        
        # Start animation
        self.animate_splash(0)
    
    def animate_splash(self, step):
        """Animate splash screen"""
        if step < 16:
            # Animate grid cells
            i = step // 4
            j = step % 4
            colors = ['#3498DB', '#E74C3C']
            symbols = ['X', 'O']
            color = colors[step % 2]
            symbol = symbols[step % 2]
            
            self.splash_cells[i][j].config(bg=color, text=symbol, fg='white')
            
            # Update loading text
            dots = '.' * ((step % 3) + 1)
            self.loading_label.config(text=f"Loading{dots:3}")
            
            # Update progress bar
            progress = (step + 1) / 16
            self.progress_bar.place(relwidth=progress)
            
            # Continue animation
            self.root.after(100, lambda: self.animate_splash(step + 1))
        else:
            # Fade effect simulation and transition to menu
            self.loading_label.config(text="Ready!", fg='#27AE60')
            self.progress_bar.config(bg='#27AE60')
            self.root.after(500, self.create_menu)
    
    def create_menu(self):
        """Create main menu with enhanced design"""
        self.clear_window()
        
        # Main container
        main_container = tk.Frame(self.root, bg=self.bg_color)
        main_container.pack(expand=True, fill='both')
        
        # Canvas for gradient background effect
        canvas = tk.Canvas(main_container, bg=self.bg_color, highlightthickness=0)
        canvas.pack(expand=True, fill='both')
        
        # Decorative circles in background
        canvas.create_oval(-50, -50, 150, 150, fill='#3498DB', outline='', stipple='gray25')
        canvas.create_oval(500, 600, 750, 850, fill='#E74C3C', outline='', stipple='gray25')
        
        # Center menu frame
        menu_frame = tk.Frame(canvas, bg='#1e2836', relief='flat')
        canvas.create_window(0, 0, window=menu_frame, anchor='center', tags='menu')
        
        # Padding
        tk.Frame(menu_frame, bg='#1e2836', height=40).pack()
        
        # Icon/Logo
        logo_font = font.Font(family='Arial', size=48, weight='bold')
        logo = tk.Label(menu_frame, text="⭕❌", font=logo_font, 
                       bg='#1e2836', fg='#ECF0F1')
        logo.pack(pady=10)
        
        # Title
        title_font = font.Font(family='Arial', size=42, weight='bold')
        title = tk.Label(menu_frame, text="TIC-TAC-TOE", 
                        font=title_font, bg='#1e2836', fg='#ECF0F1')
        title.pack(pady=5)
        
        # Subtitle
        subtitle_font = font.Font(family='Arial', size=18, weight='bold')
        subtitle = tk.Label(menu_frame, text="4×4 Edition", 
                           font=subtitle_font, bg='#1e2836', fg='#3498DB')
        subtitle.pack(pady=5)
        
        # Description with icons
        desc_font = font.Font(family='Arial', size=12)
        desc = tk.Label(menu_frame, text="🎯 4 simbol berurutan untuk menang!", 
                       font=desc_font, bg='#1e2836', fg='#BDC3C7')
        desc.pack(pady=15)
        
        # Features list
        features_frame = tk.Frame(menu_frame, bg='#1e2836')
        features_frame.pack(pady=15)
        
        feature_font = font.Font(family='Arial', size=10)
        features = [
            "🧠 AI Pintar dengan 3 Algoritma",
            "⚡ 3 Tingkat Kesulitan",
            "🎮 Mode Multiplayer Lokal"
        ]
        
        for feature in features:
            lbl = tk.Label(features_frame, text=feature, font=feature_font,
                          bg='#1e2836', fg='#95A5A6')
            lbl.pack(pady=2)
        
        tk.Frame(menu_frame, bg='#1e2836', height=20).pack()
        
        # Buttons with hover effects
        button_frame = tk.Frame(menu_frame, bg='#1e2836')
        button_frame.pack(pady=20, padx=40)
        
        button_font = font.Font(family='Arial', size=16, weight='bold')
        
        # User vs User button
        btn_pvp = tk.Button(button_frame, text="👥  User vs User", 
                           command=lambda: self.start_game('pvp'),
                           font=button_font, bg='#3498DB', fg='white',
                           padx=50, pady=18, cursor='hand2', relief='flat',
                           activebackground='#2980B9', activeforeground='white',
                           bd=0)
        btn_pvp.pack(pady=12, fill='x')
        self.add_hover_effect(btn_pvp, '#3498DB', '#2980B9')
        
        # User vs AI button
        btn_pvc = tk.Button(button_frame, text="🤖  User vs AI", 
                           command=self.show_ai_settings,
                           font=button_font, bg='#E74C3C', fg='white',
                           padx=50, pady=18, cursor='hand2', relief='flat',
                           activebackground='#C0392B', activeforeground='white',
                           bd=0)
        btn_pvc.pack(pady=12, fill='x')
        self.add_hover_effect(btn_pvc, '#E74C3C', '#C0392B')
        
        # Info button
        info_font = font.Font(family='Arial', size=11)
        btn_info = tk.Button(button_frame, text="ℹ️  Cara Bermain", 
                            command=self.show_instructions,
                            font=info_font, bg='#34495E', fg='white',
                            padx=30, pady=12, cursor='hand2', relief='flat',
                            activebackground='#2C3E50', activeforeground='white',
                            bd=0)
        btn_info.pack(pady=12, fill='x')
        self.add_hover_effect(btn_info, '#34495E', '#2C3E50')
        
        tk.Frame(menu_frame, bg='#1e2836', height=30).pack()
        
        # Footer
        footer_font = font.Font(family='Arial', size=9)
        footer = tk.Label(menu_frame, text="Made with 💙 | Artificial Intelligence Game", 
                         font=footer_font, bg='#1e2836', fg='#5a6a7a')
        footer.pack(pady=(10, 30))
        
        # Center the menu frame
        def center_menu(e=None):
            canvas.update_idletasks()
            x = canvas.winfo_width() // 2
            y = canvas.winfo_height() // 2
            canvas.coords('menu', x, y)
        
        canvas.bind('<Configure>', center_menu)
        center_menu()
    
    def add_hover_effect(self, button, normal_color, hover_color):
        """Add hover effect to buttons"""
        button.bind('<Enter>', lambda e: button.config(bg=hover_color))
        button.bind('<Leave>', lambda e: button.config(bg=normal_color))
    
    def show_instructions(self):
        """Show game instructions"""
        instructions = """
🎮 CARA BERMAIN

📋 Aturan Dasar:
• Pemain bergantian menempatkan simbol (X atau O)
• Tujuan: Buat 4 simbol berurutan
• Bisa horizontal, vertikal, atau diagonal

🤖 Mode AI:
• Minimax: Algoritma klasik pencarian optimal
• Alpha-Beta: Minimax yang lebih cepat
• Monte Carlo: Simulasi berbasis probabilitas
• Easy: Cocok untuk pemula
• Medium: Tantangan seimbang
• Hard: AI yang sangat kuat!

📊 Sistem Poin (Mode AI):
• +1 jika AI menang
• 0 jika seri
• -1 jika AI kalah

💡 Tips:
• Blok lawan sebelum mereka menang
• Buat ancaman ganda
• Kontrol pusat papan

Selamat bermain! 🎉
        """
        messagebox.showinfo("Cara Bermain", instructions)
    
    def show_ai_settings(self):
        """Show AI settings screen with enhanced design"""
        self.clear_window()
        
        # Main container with canvas
        main_container = tk.Frame(self.root, bg=self.bg_color)
        main_container.pack(expand=True, fill='both')
        
        canvas = tk.Canvas(main_container, bg=self.bg_color, highlightthickness=0)
        canvas.pack(expand=True, fill='both')
        
        # Center settings frame
        settings_frame = tk.Frame(canvas, bg='#1e2836', relief='flat')
        canvas.create_window(0, 0, window=settings_frame, anchor='center', tags='settings')
        
        tk.Frame(settings_frame, bg='#1e2836', height=30).pack()
        
        # Title with icon
        title_font = font.Font(family='Arial', size=36, weight='bold')
        title = tk.Label(settings_frame, text="🤖 Pengaturan AI", 
                        font=title_font, bg='#1e2836', fg='#ECF0F1')
        title.pack(pady=20)
        
        subtitle_font = font.Font(family='Arial', size=12)
        subtitle = tk.Label(settings_frame, text="Pilih strategi dan tingkat kesulitan", 
                           font=subtitle_font, bg='#1e2836', fg='#95A5A6')
        subtitle.pack(pady=5)
        
        # Algorithm Selection Card
        alg_card = tk.Frame(settings_frame, bg='#2C3E50', relief='flat')
        alg_card.pack(pady=20, padx=40, fill='x')
        
        tk.Frame(alg_card, bg='#2C3E50', height=15).pack()
        
        alg_title_font = font.Font(family='Arial', size=18, weight='bold')
        alg_label = tk.Label(alg_card, text="⚙️  Algoritma AI", 
                            font=alg_title_font, bg='#2C3E50', fg='#ECF0F1')
        alg_label.pack(pady=10)
        
        radio_font = font.Font(family='Arial', size=13)
        
        alg_frame = tk.Frame(alg_card, bg='#2C3E50')
        alg_frame.pack(pady=10)
        
        rb_minimax = tk.Radiobutton(alg_frame, text="🎯 Minimax (Klasik & Akurat)", 
                                    variable=self.ai_algorithm, value='minimax',
                                    font=radio_font, bg='#2C3E50', fg='#ECF0F1', 
                                    selectcolor='#34495E', activebackground='#2C3E50',
                                    cursor='hand2', indicatoron=True)
        rb_minimax.pack(pady=8, anchor='w', padx=30)
        
        rb_alphabeta = tk.Radiobutton(alg_frame, text="⚡ Alpha-Beta (Cepat & Efisien)", 
                                      variable=self.ai_algorithm, value='alphabeta',
                                      font=radio_font, bg='#2C3E50', fg='#ECF0F1', 
                                      selectcolor='#34495E', activebackground='#2C3E50',
                                      cursor='hand2', indicatoron=True)
        rb_alphabeta.pack(pady=8, anchor='w', padx=30)
        
        rb_montecarlo = tk.Radiobutton(alg_frame, text="🎲 Monte Carlo (Simulasi & Adaptif)", 
                                       variable=self.ai_algorithm, value='montecarlo',
                                       font=radio_font, bg='#2C3E50', fg='#ECF0F1', 
                                       selectcolor='#34495E', activebackground='#2C3E50',
                                       cursor='hand2', indicatoron=True)
        rb_montecarlo.pack(pady=8, anchor='w', padx=30)
        
        tk.Frame(alg_card, bg='#2C3E50', height=15).pack()
        
        # Difficulty Selection Card
        diff_card = tk.Frame(settings_frame, bg='#2C3E50', relief='flat')
        diff_card.pack(pady=20, padx=40, fill='x')
        
        tk.Frame(diff_card, bg='#2C3E50', height=15).pack()
        
        diff_label = tk.Label(diff_card, text="🎚️  Tingkat Kesulitan", 
                             font=alg_title_font, bg='#2C3E50', fg='#ECF0F1')
        diff_label.pack(pady=10)
        
        diff_frame = tk.Frame(diff_card, bg='#2C3E50')
        diff_frame.pack(pady=10)
        
        rb_easy = tk.Radiobutton(diff_frame, text="😊 Easy - Santai & Belajar", 
                                variable=self.ai_difficulty, value='easy',
                                font=radio_font, bg='#2C3E50', fg='#27AE60', 
                                selectcolor='#34495E', activebackground='#2C3E50',
                                cursor='hand2')
        rb_easy.pack(pady=8, anchor='w', padx=30)
        
        rb_medium = tk.Radiobutton(diff_frame, text="🤔 Medium - Tantangan Seimbang", 
                                   variable=self.ai_difficulty, value='medium',
                                   font=radio_font, bg='#2C3E50', fg='#F39C12', 
                                   selectcolor='#34495E', activebackground='#2C3E50',
                                   cursor='hand2')
        rb_medium.pack(pady=8, anchor='w', padx=30)
        
        rb_hard = tk.Radiobutton(diff_frame, text="🔥 Hard - Ahli & Brutal", 
                                variable=self.ai_difficulty, value='hard',
                                font=radio_font, bg='#2C3E50', fg='#E74C3C', 
                                selectcolor='#34495E', activebackground='#2C3E50',
                                cursor='hand2')
        rb_hard.pack(pady=8, anchor='w', padx=30)
        
        tk.Frame(diff_card, bg='#2C3E50', height=15).pack()
        
        # Buttons
        btn_frame = tk.Frame(settings_frame, bg='#1e2836')
        btn_frame.pack(pady=30)
        
        button_font = font.Font(family='Arial', size=15, weight='bold')
        
        btn_start = tk.Button(btn_frame, text="▶️  Mulai Bermain", 
                             command=lambda: self.start_game('pvc'),
                             font=button_font, bg='#27AE60', fg='white',
                             padx=35, pady=15, cursor='hand2', relief='flat',
                             activebackground='#229954', bd=0)
        btn_start.pack(side='left', padx=10)
        self.add_hover_effect(btn_start, '#27AE60', '#229954')
        
        btn_back = tk.Button(btn_frame, text="◀️  Kembali", 
                            command=self.create_menu,
                            font=button_font, bg='#95A5A6', fg='white',
                            padx=35, pady=15, cursor='hand2', relief='flat',
                            activebackground='#7F8C8D', bd=0)
        btn_back.pack(side='left', padx=10)
        self.add_hover_effect(btn_back, '#95A5A6', '#7F8C8D')
        
        tk.Frame(settings_frame, bg='#1e2836', height=30).pack()
        
        # Center the settings frame
        def center_settings(e=None):
            canvas.update_idletasks()
            x = canvas.winfo_width() // 2
            y = canvas.winfo_height() // 2
            canvas.coords('settings', x, y)
        
        canvas.bind('<Configure>', center_settings)
        center_settings()
        
    def start_game(self, mode):
        """Start game with selected mode"""
        self.game_mode = mode
        self.board = [['' for _ in range(4)] for _ in range(4)]
        self.current_player = 'X'
        self.game_active = True
        self.create_board()
    
    def create_board(self):
        """Create game board"""
        self.clear_window()
        
        # Main container
        main_frame = tk.Frame(self.root, bg=self.bg_color)
        main_frame.pack(expand=True, fill='both', padx=20, pady=20)
        
        # Top frame for info
        top_frame = tk.Frame(main_frame, bg='#1e2836', relief='flat')
        top_frame.pack(pady=15, fill='x')
        
        tk.Frame(top_frame, bg='#1e2836', height=10).pack()
        
        info_font = font.Font(family='Arial', size=20, weight='bold')
        self.info_label = tk.Label(top_frame, text=f"Giliran: {self.current_player}", 
                                   font=info_font, bg='#1e2836', fg='#ECF0F1')
        self.info_label.pack(pady=10)
        
        # Display AI settings if playing against AI
        if self.game_mode == 'pvc':
            settings_font = font.Font(family='Arial', size=11)
            alg_text = "Minimax" if self.ai_algorithm.get() == 'minimax' else ("Alpha-Beta" if self.ai_algorithm.get() == 'alphabeta' else "Monte Carlo")
            diff_text = self.ai_difficulty.get().capitalize()
            settings_label = tk.Label(top_frame, 
                                     text=f"🤖 AI: {alg_text} | 🎚️ Kesulitan: {diff_text}", 
                                     font=settings_font, bg='#1e2836', fg='#BDC3C7')
            settings_label.pack(pady=5)
            
            # Score display
            score_frame = tk.Frame(top_frame, bg='#1e2836')
            score_frame.pack(pady=10)
            
            score_font = font.Font(family='Arial', size=13, weight='bold')
            score_label = tk.Label(score_frame, text="📊 Skor:", 
                                  font=score_font, bg='#1e2836', fg='#ECF0F1')
            score_label.pack(side='left', padx=5)
            
            player_score_label = tk.Label(score_frame, 
                                         text=f"👤 Anda: {self.player_score}", 
                                         font=score_font, bg='#1e2836', fg='#3498DB')
            player_score_label.pack(side='left', padx=10)
            
            ai_score_label = tk.Label(score_frame, 
                                     text=f"🤖 AI: {self.ai_score}", 
                                     font=score_font, bg='#1e2836', fg='#E74C3C')
            ai_score_label.pack(side='left', padx=10)
        
        tk.Frame(top_frame, bg='#1e2836', height=10).pack()
        
        # Board frame with shadow effect
        board_container = tk.Frame(main_frame, bg=self.bg_color)
        board_container.pack(expand=True, pady=20)
        
        board_frame = tk.Frame(board_container, bg='#1e2836', relief='flat', bd=10)
        board_frame.pack()
        
        btn_font = font.Font(family='Arial', size=28, weight='bold')
        
        for i in range(4):
            for j in range(4):
                btn = tk.Button(board_frame, text='', font=btn_font,
                               width=5, height=2, bg=self.btn_color,
                               command=lambda row=i, col=j: self.make_move(row, col),
                               cursor='hand2', relief='flat', bd=0,
                               activebackground='#D5DBDB')
                btn.grid(row=i, column=j, padx=4, pady=4)
                self.buttons[i][j] = btn
                # Add subtle hover effect
                self.add_hover_effect(btn, self.btn_color, '#D5DBDB')
        
        # Bottom frame for buttons
        bottom_frame = tk.Frame(main_frame, bg=self.bg_color)
        bottom_frame.pack(pady=15)
        
        small_btn_font = font.Font(family='Arial', size=13, weight='bold')
        
        btn_restart = tk.Button(bottom_frame, text="🔄 Main Lagi", 
                               command=lambda: self.start_game(self.game_mode) if self.game_mode == 'pvp' else self.show_ai_settings(),
                               font=small_btn_font, bg='#27AE60', fg='white',
                               padx=20, pady=10, cursor='hand2', relief='flat', bd=0)
        btn_restart.pack(side='left', padx=10)
        self.add_hover_effect(btn_restart, '#27AE60', '#229954')
        
        btn_menu = tk.Button(bottom_frame, text="🏠 Menu", 
                            command=self.create_menu,
                            font=small_btn_font, bg='#95A5A6', fg='white',
                            padx=20, pady=10, cursor='hand2', relief='flat', bd=0)
        btn_menu.pack(side='left', padx=10)
        self.add_hover_effect(btn_menu, '#95A5A6', '#7F8C8D')
        
    def make_move(self, row, col):
        """Make a move on the board"""
        if not self.game_active or self.board[row][col] != '':
            return
        
        # Human player move
        if (self.game_mode == 'pvp' or 
            (self.game_mode == 'pvc' and self.current_player == 'X')):
            self.place_symbol(row, col)
        
    def place_symbol(self, row, col):
        """Place symbol on board"""
        self.board[row][col] = self.current_player
        
        # Update button
        color = self.x_color if self.current_player == 'X' else self.o_color
        self.buttons[row][col].config(text=self.current_player, fg=color, 
                                      state='disabled', disabledforeground=color,
                                      bg='#D5DBDB')
        
        # Check win
        if self.check_win(row, col):
            self.game_active = False
            self.highlight_winning_line()
            self.root.after(400, lambda: self.show_winner(self.current_player))
            return
        
        # Check draw
        if self.is_board_full():
            self.game_active = False
            self.root.after(400, lambda: self.show_winner(None))
            return
        
        # Switch player
        self.current_player = 'O' if self.current_player == 'X' else 'X'
        self.info_label.config(text=f"Giliran: {self.current_player}")
        
        # AI move
        if self.game_active and self.game_mode == 'pvc' and self.current_player == 'O':
            self.root.after(500, self.ai_move)
    
    def ai_move(self):
        """AI makes a move with randomization"""
        if not self.game_active:
            return
        
        move = None
        difficulty = self.ai_difficulty.get()
        algorithm = self.ai_algorithm.get()
        
        if difficulty == 'easy':
            if random.random() < 0.4:
                move = self.get_random_move()
            else:
                move = self.get_smart_move(algorithm, 2)
        elif difficulty == 'medium':
            if random.random() < 0.2:
                move = self.get_random_move()
            else:
                move = self.get_smart_move(algorithm, 4)
        else:  # hard
            if random.random() < 0.05:
                move = self.get_random_move()
            else:
                move = self.get_smart_move(algorithm, 6)
        
        if move:
            self.place_symbol(move[0], move[1])
    
    def get_random_move(self):
        """Get a random valid move"""
        available = [(i, j) for i in range(4) for j in range(4) if self.board[i][j] == '']
        if available:
            return random.choice(available)
        return None
    
    def get_smart_move(self, algorithm, depth):
        """Get smart move based on algorithm and depth"""
        winning_move = self.find_winning_move(self.current_player)
        if winning_move:
            return winning_move
        
        opponent = 'X' if self.current_player == 'O' else 'O'
        blocking_move = self.find_winning_move(opponent)
        if blocking_move:
            return blocking_move
        
        if algorithm == 'montecarlo':
            move = self.monte_carlo_move(depth)
        elif algorithm == 'alphabeta':
            move = self.alphabeta_move(depth)
        else:
            move = self.minimax_move(depth)
        
        if move and random.random() < 0.15:
            alternative_moves = self.get_good_moves(algorithm, depth)
            if len(alternative_moves) > 1:
                return random.choice(alternative_moves[:3])
        
        return move
    
    def get_good_moves(self, algorithm, depth):
        """Get list of good moves sorted by score"""
        moves_scores = []
        for i in range(4):
            for j in range(4):
                if self.board[i][j] == '':
                    self.board[i][j] = self.current_player
                    if algorithm == 'montecarlo':
                        score = self.simulate_monte_carlo(i, j, 50)
                    elif algorithm == 'alphabeta':
                        score = self.alphabeta(self.board, 1, -math.inf, math.inf, False, depth)
                    else:
                        score = self.minimax(self.board, 1, False, depth)
                    self.board[i][j] = ''
                    moves_scores.append(((i, j), score))
        
        moves_scores.sort(key=lambda x: x[1], reverse=True)
        return [move for move, score in moves_scores]
    
    # ============ MONTE CARLO TREE SEARCH IMPLEMENTATION ============
    
    def monte_carlo_move(self, simulations_per_move):
        """Find best move using Monte Carlo Tree Search"""
        best_score = -math.inf
        best_move = None
        
        moves = [(i, j) for i in range(4) for j in range(4) if self.board[i][j] == '']
        
        # Adjust simulations based on difficulty
        if self.ai_difficulty.get() == 'easy':
            num_simulations = simulations_per_move * 20
        elif self.ai_difficulty.get() == 'medium':
            num_simulations = simulations_per_move * 50
        else:  # hard
            num_simulations = simulations_per_move * 100
        
        for move in moves:
            score = self.simulate_monte_carlo(move[0], move[1], num_simulations)
            if score > best_score:
                best_score = score
                best_move = move
        
        return best_move
    
    def simulate_monte_carlo(self, row, col, num_simulations):
        """Run Monte Carlo simulations for a given move"""
        wins = 0
        draws = 0
        losses = 0
        
        for _ in range(num_simulations):
            # Create a copy of the board
            sim_board = copy.deepcopy(self.board)
            sim_board[row][col] = 'O'
            
            # Simulate random game from this position
            result = self.simulate_random_game(sim_board, 'X')
            
            if result == 'O':
                wins += 1
            elif result == 'draw':
                draws += 1
            else:
                losses += 1
        
        # Calculate score: wins worth more, draws neutral, losses negative
        score = (wins * 1.0) + (draws * 0.0) + (losses * -1.0)
        return score
    
    def simulate_random_game(self, board, current_player):
        """Simulate a random game to completion"""
        max_moves = 50  # Prevent infinite loops
        moves_count = 0
        
        while moves_count < max_moves:
            # Check if game is over
            winner = self.get_winner_from_board(board)
            if winner:
                return winner
            
            # Check if board is full
            if all(board[i][j] != '' for i in range(4) for j in range(4)):
                return 'draw'
            
            # Get available moves
            available_moves = [(i, j) for i in range(4) for j in range(4) if board[i][j] == '']
            
            if not available_moves:
                return 'draw'
            
            # Smart random: occasionally make winning or blocking moves
            if random.random() < 0.3:  # 30% chance to play smart
                winning_move = self.find_winning_move_on_board(board, current_player)
                if winning_move:
                    move = winning_move
                else:
                    opponent = 'X' if current_player == 'O' else 'O'
                    blocking_move = self.find_winning_move_on_board(board, opponent)
                    if blocking_move:
                        move = blocking_move
                    else:
                        move = random.choice(available_moves)
            else:
                # Random move
                move = random.choice(available_moves)
            
            # Make the move
            board[move[0]][move[1]] = current_player
            
            # Switch player
            current_player = 'O' if current_player == 'X' else 'X'
            moves_count += 1
        
        # If max moves reached, evaluate board
        return self.evaluate_board_winner(board)
    
    def get_winner_from_board(self, board):
        """Check if there's a winner on the given board"""
        # Check rows
        for i in range(4):
            if board[i][0] != '' and all(board[i][j] == board[i][0] for j in range(4)):
                return board[i][0]
        
        # Check columns
        for j in range(4):
            if board[0][j] != '' and all(board[i][j] == board[0][j] for i in range(4)):
                return board[0][j]
        
        # Check main diagonal
        if board[0][0] != '' and all(board[i][i] == board[0][0] for i in range(4)):
            return board[0][0]
        
        # Check anti-diagonal
        if board[0][3] != '' and all(board[i][3-i] == board[0][3] for i in range(4)):
            return board[0][3]
        
        return None
    
    def find_winning_move_on_board(self, board, player):
        """Find a winning move for the player on given board"""
        for i in range(4):
            for j in range(4):
                if board[i][j] == '':
                    board[i][j] = player
                    if self.check_win_on_board(board, i, j):
                        board[i][j] = ''
                        return (i, j)
                    board[i][j] = ''
        return None
    
    def check_win_on_board(self, board, row, col):
        """Check if current move wins on given board"""
        player = board[row][col]
        
        # Check row
        if all(board[row][j] == player for j in range(4)):
            return True
        
        # Check column
        if all(board[i][col] == player for i in range(4)):
            return True
        
        # Check main diagonal
        if row == col and all(board[i][i] == player for i in range(4)):
            return True
        
        # Check anti-diagonal
        if row + col == 3 and all(board[i][3-i] == player for i in range(4)):
            return True
        
        return False
    
    def evaluate_board_winner(self, board):
        """Evaluate who's winning on the board"""
        score = 0
        
        # Count threatening positions
        for i in range(4):
            row_o = sum(1 for j in range(4) if board[i][j] == 'O')
            row_x = sum(1 for j in range(4) if board[i][j] == 'X')
            if row_o > row_x:
                score += 1
            elif row_x > row_o:
                score -= 1
        
        if score > 0:
            return 'O'
        elif score < 0:
            return 'X'
        else:
            return 'draw'
    
    # ============ END OF MONTE CARLO IMPLEMENTATION ============
    
    def minimax_move(self, max_depth):
        """Find best move using Minimax algorithm"""
        best_score = -math.inf
        best_move = None
        
        moves = [(i, j) for i in range(4) for j in range(4) if self.board[i][j] == '']
        random.shuffle(moves)
        
        for i, j in moves:
            self.board[i][j] = self.current_player
            score = self.minimax(self.board, 1, False, max_depth)
            self.board[i][j] = ''
            if score > best_score:
                best_score = score
                best_move = (i, j)
        return best_move

    def minimax(self, board, depth, is_maximizing, max_depth):
        """Minimax algorithm with depth limit"""
        winner = self.get_winner()
        if winner == 'O':
            return 100 - depth
        elif winner == 'X':
            return depth - 100
        elif self.is_board_full() or depth >= max_depth:
            return self.evaluate_board()

        if is_maximizing:
            best_score = -math.inf
            for i in range(4):
                for j in range(4):
                    if board[i][j] == '':
                        board[i][j] = 'O'
                        score = self.minimax(board, depth + 1, False, max_depth)
                        board[i][j] = ''
                        best_score = max(score, best_score)
            return best_score
        else:
            best_score = math.inf
            for i in range(4):
                for j in range(4):
                    if board[i][j] == '':
                        board[i][j] = 'X'
                        score = self.minimax(board, depth + 1, True, max_depth)
                        board[i][j] = ''
                        best_score = min(score, best_score)
            return best_score
    
    def alphabeta_move(self, max_depth):
        """Find best move using Alpha-Beta Pruning"""
        best_score = -math.inf
        best_move = None
        
        moves = [(i, j) for i in range(4) for j in range(4) if self.board[i][j] == '']
        random.shuffle(moves)
        
        for i, j in moves:
            self.board[i][j] = self.current_player
            score = self.alphabeta(self.board, 1, -math.inf, math.inf, False, max_depth)
            self.board[i][j] = ''
            if score > best_score:
                best_score = score
                best_move = (i, j)
        return best_move

    def alphabeta(self, board, depth, alpha, beta, is_maximizing, max_depth):
        """Alpha-Beta Pruning algorithm"""
        winner = self.get_winner()
        if winner == 'O':
            return 100 - depth
        elif winner == 'X':
            return depth - 100
        elif self.is_board_full() or depth >= max_depth:
            return self.evaluate_board()

        if is_maximizing:
            value = -math.inf
            for i in range(4):
                for j in range(4):
                    if board[i][j] == '':
                        board[i][j] = 'O'
                        value = max(value, self.alphabeta(board, depth + 1, alpha, beta, False, max_depth))
                        board[i][j] = ''
                        alpha = max(alpha, value)
                        if alpha >= beta:
                            return value
            return value
        else:
            value = math.inf
            for i in range(4):
                for j in range(4):
                    if board[i][j] == '':
                        board[i][j] = 'X'
                        value = min(value, self.alphabeta(board, depth + 1, alpha, beta, True, max_depth))
                        board[i][j] = ''
                        beta = min(beta, value)
                        if beta <= alpha:
                            return value
            return value
    
    def evaluate_board(self):
        """Evaluate board state for better AI decisions"""
        score = 0
        
        lines = []
        
        for i in range(4):
            lines.append([self.board[i][j] for j in range(4)])
        
        for j in range(4):
            lines.append([self.board[i][j] for i in range(4)])
        
        lines.append([self.board[i][i] for i in range(4)])
        lines.append([self.board[i][3-i] for i in range(4)])
        
        for line in lines:
            score += self.evaluate_line(line)
        
        return score
    
    def evaluate_line(self, line):
        """Evaluate a single line"""
        score = 0
        o_count = line.count('O')
        x_count = line.count('X')
        empty = line.count('')
        
        if x_count == 0:
            if o_count == 3:
                score += 50
            elif o_count == 2:
                score += 10
            elif o_count == 1:
                score += 1
        
        if o_count == 0:
            if x_count == 3:
                score -= 50
            elif x_count == 2:
                score -= 10
            elif x_count == 1:
                score -= 1
        
        return score
    
    def get_winner(self):
        """Check winner for evaluation"""
        for i in range(4):
            if self.board[i][0] != '' and all(self.board[i][j] == self.board[i][0] for j in range(4)):
                return self.board[i][0]
        
        for j in range(4):
            if self.board[0][j] != '' and all(self.board[i][j] == self.board[0][j] for i in range(4)):
                return self.board[0][j]
        
        if self.board[0][0] != '' and all(self.board[i][i] == self.board[0][0] for i in range(4)):
            return self.board[0][0]
        
        if self.board[0][3] != '' and all(self.board[i][3-i] == self.board[0][3] for i in range(4)):
            return self.board[0][3]
        
        return None
    
    def find_winning_move(self, player):
        """Find a winning move for the player"""
        for i in range(4):
            for j in range(4):
                if self.board[i][j] == '':
                    self.board[i][j] = player
                    if self.check_win(i, j):
                        self.board[i][j] = ''
                        return (i, j)
                    self.board[i][j] = ''
        return None
    
    def check_win(self, row, col):
        """Check if current move wins the game"""
        player = self.board[row][col]
        
        count = 0
        start_col = col
        for j in range(4):
            if self.board[row][j] == player:
                count += 1
                if count == 1:
                    start_col = j
                if count == 4:
                    self.winning_line = [(row, start_col + i) for i in range(4)]
                    return True
            else:
                count = 0
                start_col = j + 1
        
        count = 0
        start_row = row
        for i in range(4):
            if self.board[i][col] == player:
                count += 1
                if count == 1:
                    start_row = i
                if count == 4:
                    self.winning_line = [(start_row + i, col) for i in range(4)]
                    return True
            else:
                count = 0
                start_row = i + 1
        
        for start_row in range(1):
            for start_col in range(1):
                if all(self.board[start_row + i][start_col + i] == player for i in range(4)):
                    self.winning_line = [(start_row + i, start_col + i) for i in range(4)]
                    return True
        
        for start_row in range(1):
            for start_col in range(3, 4):
                if all(self.board[start_row + i][start_col - i] == player for i in range(4)):
                    self.winning_line = [(start_row + i, start_col - i) for i in range(4)]
                    return True
        
        return False
    
    def highlight_winning_line(self):
        """Highlight the winning line"""
        for row, col in self.winning_line:
            self.buttons[row][col].config(bg=self.win_color)
    
    def is_board_full(self):
        """Check if board is full"""
        return all(self.board[i][j] != '' for i in range(4) for j in range(4))
    
    def show_winner(self, winner):
        """Show winner message"""
        # Update scores for AI mode
        if self.game_mode == 'pvc':
            if winner == 'X':
                self.player_score += 1
                message = "🎉 Selamat! Anda Menang! 🎉\n\n📊 Menghasilkan skor: +1"
            elif winner == 'O':
                self.ai_score += 1
                message = "🤖 AI Menang! Coba Lagi! 💪\n\n📊 Menghasilkan skor: -1 jika AI kalah"
            else:
                message = "🤝 Permainan Seri! 🤝\n\n📊 Menghasilkan skor: 0 jika seri"
        else:
            if winner:
                message = f"🎉 Selamat! Pemain {winner} Menang! 🎉"
            else:
                message = "🤝 Permainan Seri! 🤝"
        
        messagebox.showinfo("Game Over", message)
    
    def clear_window(self):
        """Clear all widgets from window"""
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("700x850")
    root.minsize(600, 750)
    root.resizable(True, True)
    game = TicTacToe4x4(root)
    root.mainloop()