#!/usr/bin/env python3
"""
Advanced Geometry Dash Game using Python Turtle Graphics
Enhanced version with multiple obstacle types, power-ups, and particle effects.
"""

import turtle
import random
import time
import math

class Particle:
    def __init__(self, x, y, color="yellow"):
        self.turtle = turtle.Turtle()
        self.turtle.shape("circle")
        self.turtle.color(color)
        self.turtle.penup()
        self.turtle.goto(x, y)
        self.turtle.shapesize(0.2)
        self.dx = random.uniform(-3, 3)
        self.dy = random.uniform(-3, 3)
        self.life = 30

class PowerUp:
    def __init__(self, x, y, power_type="shield"):
        self.turtle = turtle.Turtle()
        self.turtle.shape("circle")
        self.turtle.color("gold")
        self.turtle.penup()
        self.turtle.goto(x, y)
        self.turtle.shapesize(0.5)
        self.power_type = power_type
        self.active = True

class AdvancedGeometryDash:
    def __init__(self):
        # Set up the screen
        self.screen = turtle.Screen()
        self.screen.title("Advanced Geometry Dash")
        self.screen.bgcolor("black")
        self.screen.setup(width=800, height=400)
        self.screen.tracer(0)
        
        # Game variables
        self.score = 0
        self.high_score = 0
        self.game_speed = 5
        self.gravity = 0.8
        self.jump_power = -15
        self.ground_y = -150
        self.game_running = True
        self.power_up_active = False
        self.power_up_timer = 0
        
        # Create player
        self.player = turtle.Turtle()
        self.player.shape("square")
        self.player.color("cyan")
        self.player.penup()
        self.player.goto(-300, self.ground_y + 20)
        self.player.dy = 0
        self.player.on_ground = True
        
        # Create ground
        self.ground = turtle.Turtle()
        self.ground.shape("square")
        self.ground.color("white")
        self.ground.penup()
        self.ground.goto(0, self.ground_y)
        self.ground.shapesize(stretch_wid=2, stretch_len=1000)
        
        # Create background stars
        self.stars = []
        self.create_stars()
        
        # Create game objects
        self.obstacles = []
        self.power_ups = []
        self.particles = []
        self.obstacle_spawn_timer = 0
        self.power_up_spawn_timer = 0
        
        # Create displays
        self.score_display = turtle.Turtle()
        self.score_display.hideturtle()
        self.score_display.penup()
        self.score_display.color("white")
        self.score_display.goto(-350, 150)
        
        self.high_score_display = turtle.Turtle()
        self.high_score_display.hideturtle()
        self.high_score_display.penup()
        self.high_score_display.color("yellow")
        self.high_score_display.goto(-350, 130)
        
        self.game_over_display = turtle.Turtle()
        self.game_over_display.hideturtle()
        self.game_over_display.penup()
        self.game_over_display.color("red")
        
        # Bind keys
        self.screen.listen()
        self.screen.onkey(self.jump, "space")
        self.screen.onkey(self.jump, "Up")
        self.screen.onkey(self.restart_game, "r")
    
    def create_stars(self):
        """Create background stars"""
        for _ in range(50):
            star = turtle.Turtle()
            star.shape("circle")
            star.color("white")
            star.penup()
            star.goto(random.randint(-400, 400), random.randint(-200, 200))
            star.shapesize(0.1)
            self.stars.append(star)
    
    def update_stars(self):
        """Update star positions for parallax effect"""
        for star in self.stars:
            star.setx(star.xcor() - self.game_speed * 0.1)
            if star.xcor() < -400:
                star.goto(400, random.randint(-200, 200))
    
    def jump(self):
        """Make the player jump"""
        if self.player.on_ground and self.game_running:
            self.player.dy = self.jump_power
            self.player.on_ground = False
            # Create jump particles
            self.create_particles(self.player.xcor(), self.player.ycor(), "cyan")
    
    def create_particles(self, x, y, color="yellow"):
        """Create particle effects"""
        for _ in range(5):
            self.particles.append(Particle(x, y, color))
    
    def update_particles(self):
        """Update particle positions and life"""
        for particle in self.particles[:]:
            particle.turtle.setx(particle.turtle.xcor() + particle.dx)
            particle.turtle.sety(particle.turtle.ycor() + particle.dy)
            particle.life -= 1
            
            if particle.life <= 0:
                particle.turtle.hideturtle()
                self.particles.remove(particle)
    
    def create_obstacle(self):
        """Create a new obstacle with different types"""
        obstacle_types = ["spike", "block", "flying"]
        obstacle_type = random.choice(obstacle_types)
        
        obstacle = turtle.Turtle()
        obstacle.shape("square")
        obstacle.penup()
        
        if obstacle_type == "spike":
            obstacle.color("red")
            obstacle.goto(400, self.ground_y + 20)
            obstacle.shapesize(stretch_wid=1, stretch_len=1)
        elif obstacle_type == "block":
            obstacle.color("orange")
            obstacle.goto(400, self.ground_y + 20)
            obstacle.shapesize(stretch_wid=random.randint(1, 3), stretch_len=1)
        else:  # flying
            obstacle.color("purple")
            obstacle.goto(400, self.ground_y + random.randint(40, 80))
            obstacle.shapesize(stretch_wid=1, stretch_len=1)
        
        obstacle.obstacle_type = obstacle_type
        self.obstacles.append(obstacle)
    
    def create_power_up(self):
        """Create a power-up"""
        power_up = PowerUp(400, self.ground_y + random.randint(30, 100))
        self.power_ups.append(power_up)
    
    def update_player(self):
        """Update player physics"""
        if not self.player.on_ground:
            self.player.dy += self.gravity
            self.player.sety(self.player.ycor() + self.player.dy)
            
            if self.player.ycor() <= self.ground_y + 20:
                self.player.sety(self.ground_y + 20)
                self.player.dy = 0
                self.player.on_ground = True
                # Create landing particles
                self.create_particles(self.player.xcor(), self.player.ycor(), "white")
        
        # Update power-up effect
        if self.power_up_active:
            self.power_up_timer -= 1
            if self.power_up_timer <= 0:
                self.power_up_active = False
                self.player.color("cyan")
    
    def update_obstacles(self):
        """Update obstacle positions and check collisions"""
        for obstacle in self.obstacles[:]:
            obstacle.setx(obstacle.xcor() - self.game_speed)
            
            if obstacle.xcor() < -400:
                obstacle.hideturtle()
                self.obstacles.remove(obstacle)
                self.score += 10
            
            # Check collision with player
            if self.check_collision(self.player, obstacle):
                if self.power_up_active:
                    # Destroy obstacle if power-up is active
                    obstacle.hideturtle()
                    self.obstacles.remove(obstacle)
                    self.create_particles(obstacle.xcor(), obstacle.ycor(), "gold")
                else:
                    self.game_over()
    
    def update_power_ups(self):
        """Update power-up positions and check collection"""
        for power_up in self.power_ups[:]:
            power_up.turtle.setx(power_up.turtle.xcor() - self.game_speed)
            
            if power_up.turtle.xcor() < -400:
                power_up.turtle.hideturtle()
                self.power_ups.remove(power_up)
            
            # Check if player collected power-up
            if self.check_collision(self.player, power_up.turtle):
                self.collect_power_up(power_up)
    
    def collect_power_up(self, power_up):
        """Collect a power-up"""
        self.power_up_active = True
        self.power_up_timer = 300  # 5 seconds at 60 FPS
        self.player.color("gold")
        power_up.turtle.hideturtle()
        self.power_ups.remove(power_up)
        self.create_particles(self.player.xcor(), self.player.ycor(), "gold")
    
    def check_collision(self, obj1, obj2):
        """Check collision between two objects"""
        x1, y1 = obj1.xcor(), obj1.ycor()
        x2, y2 = obj2.xcor(), obj2.ycor()
        
        return abs(x1 - x2) < 20 and abs(y1 - y2) < 20
    
    def game_over(self):
        """Handle game over"""
        self.game_running = False
        
        # Update high score
        if self.score > self.high_score:
            self.high_score = self.score
        
        self.game_over_display.clear()
        self.game_over_display.goto(0, 0)
        self.game_over_display.write("GAME OVER!", align="center", font=("Arial", 24, "bold"))
        self.game_over_display.goto(0, -30)
        self.game_over_display.write(f"Final Score: {self.score}", align="center", font=("Arial", 16, "normal"))
        self.game_over_display.goto(0, -60)
        self.game_over_display.write("Press 'R' to restart", align="center", font=("Arial", 12, "normal"))
    
    def restart_game(self):
        """Restart the game"""
        # Reset game variables
        self.score = 0
        self.game_speed = 5
        self.game_running = True
        self.power_up_active = False
        self.power_up_timer = 0
        
        # Reset player
        self.player.goto(-300, self.ground_y + 20)
        self.player.dy = 0
        self.player.on_ground = True
        self.player.color("cyan")
        
        # Clear game objects
        for obstacle in self.obstacles:
            obstacle.hideturtle()
        self.obstacles.clear()
        
        for power_up in self.power_ups:
            power_up.turtle.hideturtle()
        self.power_ups.clear()
        
        for particle in self.particles:
            particle.turtle.hideturtle()
        self.particles.clear()
        
        # Clear displays
        self.game_over_display.clear()
        self.score_display.clear()
        self.high_score_display.clear()
    
    def update_displays(self):
        """Update score and high score displays"""
        self.score_display.clear()
        self.score_display.write(f"Score: {self.score}", align="left", font=("Arial", 16, "normal"))
        
        self.high_score_display.clear()
        self.high_score_display.write(f"High Score: {self.high_score}", align="left", font=("Arial", 12, "normal"))
    
    def spawn_objects(self):
        """Spawn obstacles and power-ups"""
        self.obstacle_spawn_timer += 1
        self.power_up_spawn_timer += 1
        
        if self.obstacle_spawn_timer > random.randint(50, 150):
            self.create_obstacle()
            self.obstacle_spawn_timer = 0
        
        if self.power_up_spawn_timer > random.randint(200, 400):
            self.create_power_up()
            self.power_up_spawn_timer = 0
    
    def increase_difficulty(self):
        """Increase game difficulty over time"""
        if self.score > 0 and self.score % 100 == 0:
            self.game_speed += 0.5
    
    def run(self):
        """Main game loop"""
        while True:
            if self.game_running:
                # Update game elements
                self.update_player()
                self.update_obstacles()
                self.update_power_ups()
                self.update_particles()
                self.update_stars()
                self.spawn_objects()
                self.increase_difficulty()
                self.update_displays()
            
            # Update screen
            self.screen.update()
            time.sleep(0.016)  # ~60 FPS

def main():
    """Start the advanced game"""
    print("=== Advanced Geometry Dash ===")
    print("Controls:")
    print("- SPACE or UP ARROW: Jump")
    print("- R: Restart game")
    print("- Close window to quit")
    print("\nFeatures:")
    print("- Multiple obstacle types (spikes, blocks, flying)")
    print("- Power-ups (gold circles)")
    print("- Particle effects")
    print("- Parallax star background")
    print("- High score tracking")
    print("\nStarting game...")
    
    game = AdvancedGeometryDash()
    try:
        game.run()
    except turtle.Terminator:
        print("Game closed.")
    except KeyboardInterrupt:
        print("Game interrupted.")

if __name__ == "__main__":
    main() 