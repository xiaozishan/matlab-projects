class GoldMiner {
    constructor() {
        this.canvas = document.getElementById('gameCanvas');
        this.ctx = this.canvas.getContext('2d');
        this.width = this.canvas.width;
        this.height = this.canvas.height;
        
        this.score = 0;
        this.targetScore = 500;
        this.timeLeft = 60;
        this.level = 1;
        this.gameRunning = false;
        this.gamePaused = false;
        
        this.hook = {
            x: this.width / 2,
            y: 50,
            angle: 0,
            length: 80,
            speed: 0.01,
            direction: 1,
            maxLength: this.height - 100,
            state: 'swinging', // 'swinging', 'extending', 'retracting'
            speedExtend: 8,
            speedRetract: 8,
            caughtItem: null
        };
        
        this.items = [];
        this.generateItems();
        
        this.miner = {
            x: this.width / 2,
            y: 20,
            width: 40,
            height: 30
        };
        
        this.bindEvents();
        this.draw();
    }
    
    generateItems() {
        this.items = [];
        
        // 生成黄金
        const goldCount = 5 + this.level * 2;
        for (let i = 0; i < goldCount; i++) {
            this.items.push({
                type: 'gold',
                x: 50 + Math.random() * (this.width - 100),
                y: 150 + Math.random() * (this.height - 250),
                radius: 15 + Math.random() * 20,
                value: Math.floor(50 + Math.random() * 100) * this.level,
                weight: 1,
                color: '#ffd700'
            });
        }
        
        // 生成石头
        const rockCount = 3 + this.level;
        for (let i = 0; i < rockCount; i++) {
            this.items.push({
                type: 'rock',
                x: 50 + Math.random() * (this.width - 100),
                y: 150 + Math.random() * (this.height - 250),
                radius: 20 + Math.random() * 25,
                value: 10,
                weight: 3,
                color: '#808080'
            });
        }
        
        // 生成钻石
        const diamondCount = Math.floor(this.level / 2) + 1;
        for (let i = 0; i < diamondCount; i++) {
            this.items.push({
                type: 'diamond',
                x: 50 + Math.random() * (this.width - 100),
                y: 200 + Math.random() * (this.height - 300),
                radius: 8,
                value: 500 * this.level,
                weight: 0.5,
                color: '#00ffff'
            });
        }
    }
    
    bindEvents() {
        this.canvas.addEventListener('click', () => this.extendHook());
        document.addEventListener('keydown', (e) => {
            if (e.code === 'Space' || e.code === 'ArrowDown') {
                e.preventDefault();
                this.extendHook();
            }
        });
        
        document.getElementById('startBtn').addEventListener('click', () => this.startGame());
        document.getElementById('restartBtn').addEventListener('click', () => this.restartGame());
    }
    
    extendHook() {
        if (this.gameRunning && this.hook.state === 'swinging') {
            this.hook.state = 'extending';
        }
    }
    
    startGame() {
        this.gameRunning = true;
        this.gamePaused = false;
        this.score = 0;
        this.targetScore = 500 * this.level;
        this.timeLeft = 60;
        this.hook.state = 'swinging';
        this.hook.caughtItem = null;
        this.hook.length = 80;
        this.generateItems();
        
        document.getElementById('startBtn').style.display = 'none';
        document.getElementById('restartBtn').style.display = 'none';
        document.getElementById('message').classList.remove('show');
        
        this.updateUI();
        this.gameLoop();
        this.startTimer();
    }
    
    restartGame() {
        this.level = 1;
        this.startGame();
    }
    
    startTimer() {
        this.timerInterval = setInterval(() => {
            if (this.gameRunning && !this.gamePaused) {
                this.timeLeft--;
                this.updateUI();
                
                if (this.timeLeft <= 0) {
                    this.endLevel();
                }
            }
        }, 1000);
    }
    
    endLevel() {
        this.gameRunning = false;
        clearInterval(this.timerInterval);
        
        const message = document.getElementById('message');
        
        if (this.score >= this.targetScore) {
            this.level++;
            message.innerHTML = `恭喜过关！<br>得分: ${this.score}<br>目标: ${this.targetScore}<br><br>即将进入第 ${this.level} 关`;
            message.classList.add('show');
            
            setTimeout(() => {
                message.classList.remove('show');
                this.startGame();
            }, 3000);
        } else {
            message.innerHTML = `游戏结束！<br>最终得分: ${this.score}<br>目标: ${this.targetScore}<br>到达关卡: ${this.level}`;
            message.classList.add('show');
            document.getElementById('restartBtn').style.display = 'block';
        }
    }
    
    updateUI() {
        document.getElementById('score').textContent = this.score;
        document.getElementById('target').textContent = this.targetScore;
        document.getElementById('time').textContent = this.timeLeft;
        document.getElementById('level').textContent = this.level;
    }
    
    update() {
        if (!this.gameRunning || this.gamePaused) return;
        
        // 更新钩子
        if (this.hook.state === 'swinging') {
            this.hook.angle += this.hook.speed * this.hook.direction;
            
            if (this.hook.angle > Math.PI / 4 || this.hook.angle < -Math.PI / 4) {
                this.hook.direction *= -1;
            }
        } else if (this.hook.state === 'extending') {
            this.hook.length += this.hook.speedExtend;
            
            // 检测碰撞
            const hookEnd = this.getHookEnd();
            
            // 检测边界
            if (hookEnd.y >= this.height - 20 || hookEnd.x <= 0 || hookEnd.x >= this.width) {
                this.hook.state = 'retracting';
            }
            
            // 检测物品碰撞
            for (let i = 0; i < this.items.length; i++) {
                const item = this.items[i];
                const dx = hookEnd.x - item.x;
                const dy = hookEnd.y - item.y;
                const distance = Math.sqrt(dx * dx + dy * dy);
                
                if (distance < item.radius + 10) {
                    this.hook.caughtItem = item;
                    this.items.splice(i, 1);
                    this.hook.state = 'retracting';
                    break;
                }
            }
        } else if (this.hook.state === 'retracting') {
            const speed = this.hook.caughtItem 
                ? this.hook.speedRetract / this.hook.caughtItem.weight 
                : this.hook.speedRetract;
            
            this.hook.length -= speed;
            
            if (this.hook.length <= 80) {
                this.hook.length = 80;
                this.hook.state = 'swinging';
                
                if (this.hook.caughtItem) {
                    this.score += this.hook.caughtItem.value;
                    this.hook.caughtItem = null;
                    this.updateUI();
                }
            }
        }
    }
    
    getHookEnd() {
        return {
            x: this.hook.x + Math.sin(this.hook.angle) * this.hook.length,
            y: this.hook.y + Math.cos(this.hook.angle) * this.hook.length
        };
    }
    
    draw() {
        this.ctx.clearRect(0, 0, this.width, this.height);
        
        // 绘制背景装饰
        this.drawBackground();
        
        // 绘制矿工
        this.drawMiner();
        
        // 绘制钩子线
        this.drawHook();
        
        // 绘制物品
        this.items.forEach(item => this.drawItem(item));
        
        // 绘制抓取的物品
        if (this.hook.caughtItem) {
            const hookEnd = this.getHookEnd();
            this.drawItem(this.hook.caughtItem, hookEnd.x, hookEnd.y);
        }
    }
    
    drawBackground() {
        // 绘制地下层
        this.ctx.fillStyle = '#1a2a20';
        this.ctx.fillRect(0, 120, this.width, this.height - 120);
        
        // 绘制地面
        this.ctx.fillStyle = '#4a3728';
        this.ctx.fillRect(0, 100, this.width, 20);
        
        // 绘制草地
        this.ctx.fillStyle = '#2d5a3e';
        this.ctx.fillRect(0, 80, this.width, 20);
    }
    
    drawMiner() {
        // 绘制矿工小车
        this.ctx.fillStyle = '#8B4513';
        this.ctx.fillRect(this.miner.x - 20, this.miner.y - 10, 40, 20);
        
        // 绘制轮子
        this.ctx.fillStyle = '#333';
        this.ctx.beginPath();
        this.ctx.arc(this.miner.x - 12, this.miner.y + 10, 6, 0, Math.PI * 2);
        this.ctx.fill();
        this.ctx.beginPath();
        this.ctx.arc(this.miner.x + 12, this.miner.y + 10, 6, 0, Math.PI * 2);
        this.ctx.fill();
        
        // 绘制矿工身体
        this.ctx.fillStyle = '#4169E1';
        this.ctx.fillRect(this.miner.x - 8, this.miner.y - 25, 16, 20);
        
        // 绘制矿工头部
        this.ctx.fillStyle = '#FFE4C4';
        this.ctx.beginPath();
        this.ctx.arc(this.miner.x, this.miner.y - 32, 8, 0, Math.PI * 2);
        this.ctx.fill();
        
        // 绘制矿工帽子
        this.ctx.fillStyle = '#8B4513';
        this.ctx.beginPath();
        this.ctx.arc(this.miner.x, this.miner.y - 36, 9, Math.PI, 0);
        this.ctx.fill();
    }
    
    drawHook() {
        const hookEnd = this.getHookEnd();
        
        // 绘制绳子
        this.ctx.strokeStyle = '#333';
        this.ctx.lineWidth = 2;
        this.ctx.beginPath();
        this.ctx.moveTo(this.hook.x, this.hook.y);
        this.ctx.lineTo(hookEnd.x, hookEnd.y);
        this.ctx.stroke();
        
        // 绘制钩子
        this.ctx.strokeStyle = '#555';
        this.ctx.lineWidth = 3;
        this.ctx.beginPath();
        this.ctx.moveTo(hookEnd.x, hookEnd.y);
        this.ctx.lineTo(hookEnd.x - 10, hookEnd.y + 15);
        this.ctx.quadraticCurveTo(hookEnd.x - 5, hookEnd.y + 20, hookEnd.x, hookEnd.y + 10);
        this.ctx.stroke();
    }
    
    drawItem(item, x, y) {
        const posX = x !== undefined ? x : item.x;
        const posY = y !== undefined ? y : item.y;
        
        if (item.type === 'gold') {
            // 绘制金块
            this.ctx.fillStyle = item.color;
            this.ctx.beginPath();
            this.ctx.arc(posX, posY, item.radius, 0, Math.PI * 2);
            this.ctx.fill();
            
            // 添加高光
            this.ctx.fillStyle = '#FFF8DC';
            this.ctx.beginPath();
            this.ctx.arc(posX - item.radius * 0.3, posY - item.radius * 0.3, item.radius * 0.3, 0, Math.PI * 2);
            this.ctx.fill();
            
        } else if (item.type === 'rock') {
            // 绘制石头
            this.ctx.fillStyle = item.color;
            this.ctx.beginPath();
            this.ctx.moveTo(posX - item.radius, posY);
            this.ctx.lineTo(posX - item.radius * 0.5, posY - item.radius * 0.8);
            this.ctx.lineTo(posX + item.radius * 0.5, posY - item.radius * 0.6);
            this.ctx.lineTo(posX + item.radius, posY);
            this.ctx.lineTo(posX + item.radius * 0.6, posY + item.radius * 0.8);
            this.ctx.lineTo(posX - item.radius * 0.4, posY + item.radius * 0.6);
            this.ctx.closePath();
            this.ctx.fill();
            
            // 添加纹理
            this.ctx.strokeStyle = '#666';
            this.ctx.lineWidth = 1;
            this.ctx.beginPath();
            this.ctx.moveTo(posX - item.radius * 0.5, posY - item.radius * 0.3);
            this.ctx.lineTo(posX + item.radius * 0.3, posY + item.radius * 0.3);
            this.ctx.stroke();
            
        } else if (item.type === 'diamond') {
            // 绘制钻石
            this.ctx.fillStyle = item.color;
            this.ctx.beginPath();
            this.ctx.moveTo(posX, posY - item.radius);
            this.ctx.lineTo(posX + item.radius * 0.7, posY);
            this.ctx.lineTo(posX, posY + item.radius);
            this.ctx.lineTo(posX - item.radius * 0.7, posY);
            this.ctx.closePath();
            this.ctx.fill();
            
            // 添加闪烁效果
            this.ctx.fillStyle = '#fff';
            this.ctx.beginPath();
            this.ctx.arc(posX - item.radius * 0.2, posY - item.radius * 0.3, 2, 0, Math.PI * 2);
            this.ctx.fill();
        }
    }
    
    gameLoop() {
        if (!this.gameRunning) return;
        
        this.update();
        this.draw();
        
        requestAnimationFrame(() => this.gameLoop());
    }
}

// 初始化游戏
const game = new GoldMiner();