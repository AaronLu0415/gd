#!/usr/bin/env python3
"""
Geometry Dash Game using Python Turtle Graphics
A 2D platformer where you control a character that moves forward automatically
and you need to jump over obstacles.
"""

import turtle
import random
import time
import math

class GeometryDash:
    def __init__(self):
        # Set up the screen
        self.screen = turtle.Screen()
        self.screen.title("Geometry Dash")
        self.screen.bgcolor("black")
        self.screen.setup(width=800, height=400)
        self.screen.tracer(0)  # Turn off animation for better performance
        
        # Game variables
        self.score = 0
        self.game_speed = 5
        self.gravity = 0.8
        self.jump_power = -15
        self.ground_y = -150
        self.game_running = True
        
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
        
        # Create obstacles list
        self.obstacles = []
        self.obstacle_spawn_timer = 0
        
        # Create score display
        self.score_display = turtle.Turtle()
        self.score_display.hideturtle()
        self.score_display.penup()
        self.score_display.color("white")
        self.score_display.goto(-350, 150)
        
        # Create game over display
        self.game_over_display = turtle.Turtle()
        self.game_over_display.hideturtle()
        self.game_over_display.penup()
        self.game_over_display.color("red")
        
        # Bind keys
        self.screen.listen()
        self.screen.onkey(self.jump, "space")
        self.screen.onkey(self.jump, "Up")
        self.screen.onkey(self.restart_game, "r")
        
    def jump(self):
        """Make the player jump"""
        if self.player.on_ground and self.game_running:
            self.player.dy = self.jump_power
            self.player.on_ground = False
    
    def create_obstacle(self):
        """Create a new obstacle"""
        obstacle = turtle.Turtle()
        obstacle.shape("square")
        obstacle.color("red")
        obstacle.penup()
        obstacle.goto(400, self.ground_y + random.randint(20, 60))
        obstacle.shapesize(stretch_wid=random.randint(1, 3), stretch_len=1)
        self.obstacles.append(obstacle)
    
    def update_player(self):
        """Update player physics"""
        if not self.player.on_ground:
            self.player.dy += self.gravity
            self.player.sety(self.player.ycor() + self.player.dy)
            
            # Check if player hit the ground
            if self.player.ycor() <= self.ground_y + 20:
                self.player.sety(self.ground_y + 20)
                self.player.dy = 0
                self.player.on_ground = True
    
    def update_obstacles(self):
        """Update obstacle positions and check collisions"""
        for obstacle in self.obstacles[:]:
            obstacle.setx(obstacle.xcor() - self.game_speed)
            
            # Remove obstacles that are off screen
            if obstacle.xcor() < -400:
                obstacle.hideturtle()
                self.obstacles.remove(obstacle)
                self.score += 10
            
            # Check collision with player
            if self.check_collision(self.player, obstacle):
                self.game_over()
    
    def check_collision(self, player, obstacle):
        """Check if player collides with obstacle"""
        player_x, player_y = player.xcor(), player.ycor()
        obstacle_x, obstacle_y = obstacle.xcor(), obstacle.ycor()
        
        # Simple collision detection
        if (abs(player_x - obstacle_x) < 20 and 
            abs(player_y - obstacle_y) < 20):
            return True
        return False
    
    def game_over(self):
        """Handle game over"""
        self.game_running = False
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
        
        # Reset player
        self.player.goto(-300, self.ground_y + 20)
        self.player.dy = 0
        self.player.on_ground = True
        
        # Clear obstacles
        for obstacle in self.obstacles:
            obstacle.hideturtle()
        self.obstacles.clear()
        
        # Clear displays
        self.game_over_display.clear()
        self.score_display.clear()
    
    def update_score(self):
        """Update score display"""
        self.score_display.clear()
        self.score_display.write(f"Score: {self.score}", align="left", font=("Arial", 16, "normal"))
    
    def spawn_obstacles(self):
        """Spawn obstacles at random intervals"""
        self.obstacle_spawn_timer += 1
        if self.obstacle_spawn_timer > random.randint(50, 150):
            self.create_obstacle()
            self.obstacle_spawn_timer = 0
    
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
                self.spawn_obstacles()
                self.increase_difficulty()
                self.update_score()
            
            # Update screen
            self.screen.update()
            time.sleep(0.016)  # ~60 FPS

def main():
    """Start the game"""
    print("=== Geometry Dash ===")
    print("Controls:")
    print("- SPACE or UP ARROW: Jump")
    print("- R: Restart game")
    print("- Close window to quit")
    print("\nStarting game...")
    
    game = GeometryDash()
    try:
        game.run()
    except turtle.Terminator:
        print("Game closed.")
    except KeyboardInterrupt:
        print("Game interrupted.")

if __name__ == "__main__":
    main() 