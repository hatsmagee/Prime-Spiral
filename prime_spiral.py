#!/usr/bin/env python3
"""
Prime Spiral Animation (Ulam Spiral)
Visualizes prime numbers arranged in a spiral pattern, revealing interesting diagonal patterns.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle
import math


def is_prime(n):
    """Check if a number is prime using optimized trial division."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    # Check odd divisors up to sqrt(n)
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


def generate_spiral_coordinates(n):
    """
    Generate coordinates for an Ulam spiral.
    Returns a list of (x, y, value) tuples.
    """
    coords = []
    x, y = 0, 0
    dx, dy = 0, -1  # Start moving up

    for i in range(n * n):
        coords.append((x, y, i + 1))

        # Check if we need to turn
        if x == y or (x < 0 and x == -y) or (x > 0 and x == 1 - y):
            dx, dy = -dy, dx  # Turn right

        x, y = x + dx, y + dy

    return coords


class PrimeSpiralAnimator:
    """Animated visualization of the Ulam prime spiral."""

    def __init__(self, size=50, cell_size=0.5, fps=30):
        """
        Initialize the prime spiral animator.

        Args:
            size: Size of the spiral (size x size grid)
            cell_size: Size of each cell in the visualization
            fps: Frames per second for the animation
        """
        self.size = size
        self.cell_size = cell_size
        self.fps = fps
        self.coords = generate_spiral_coordinates(size)
        self.primes = {coord[2] for coord in self.coords if is_prime(coord[2])}

        # Setup the plot
        self.fig, self.ax = plt.subplots(figsize=(12, 12))
        self.ax.set_aspect('equal')
        self.ax.set_xlim(-size/2 - 1, size/2 + 1)
        self.ax.set_ylim(-size/2 - 1, size/2 + 1)
        self.ax.set_facecolor('#0a0a0a')
        self.fig.patch.set_facecolor('#0a0a0a')

        # Remove ticks
        self.ax.set_xticks([])
        self.ax.set_yticks([])

        # Title
        self.title = self.ax.text(0, size/2 + 0.5, 'Prime Spiral (Ulam Spiral)',
                                  ha='center', va='bottom', fontsize=20,
                                  color='white', weight='bold')
        self.counter = self.ax.text(0, -size/2 - 0.5, '',
                                   ha='center', va='top', fontsize=14,
                                   color='white')

        # Storage for drawn elements
        self.patches = []

    def init(self):
        """Initialize animation."""
        return []

    def update(self, frame):
        """Update function for animation."""
        # Number of cells to add per frame (speeds up the animation)
        cells_per_frame = max(1, len(self.coords) // (self.fps * 10))

        start_idx = frame * cells_per_frame
        end_idx = min(start_idx + cells_per_frame, len(self.coords))

        for idx in range(start_idx, end_idx):
            if idx >= len(self.coords):
                break

            x, y, value = self.coords[idx]

            # Determine color based on whether it's prime
            if value in self.primes:
                color = '#00ff41'  # Bright green for primes
                alpha = 0.9
                zorder = 2
            else:
                color = '#1a1a1a'  # Dark gray for non-primes
                alpha = 0.3
                zorder = 1

            # Draw the cell
            rect = Rectangle((x - self.cell_size/2, y - self.cell_size/2),
                           self.cell_size, self.cell_size,
                           facecolor=color, edgecolor='#333333',
                           linewidth=0.5, alpha=alpha, zorder=zorder)
            self.ax.add_patch(rect)
            self.patches.append(rect)

        # Update counter
        current_count = min(end_idx, len(self.coords))
        prime_count = sum(1 for i in range(current_count) if self.coords[i][2] in self.primes)
        self.counter.set_text(f'Numbers: {current_count}/{len(self.coords)} | Primes: {prime_count}')

        return self.patches + [self.counter]

    def animate(self, save_as=None):
        """
        Run the animation.

        Args:
            save_as: If provided, save animation to this filename (e.g., 'spiral.gif')
        """
        cells_per_frame = max(1, len(self.coords) // (self.fps * 10))
        frames = len(self.coords) // cells_per_frame + 1

        anim = FuncAnimation(self.fig, self.update, init_func=self.init,
                           frames=frames, interval=1000/self.fps,
                           blit=False, repeat=False)

        if save_as:
            print(f"Saving animation to {save_as}...")
            anim.save(save_as, writer='pillow', fps=self.fps)
            print("Animation saved!")

        plt.tight_layout()
        plt.show()

        return anim


def create_static_spiral(size=100, filename='prime_spiral_static.png'):
    """
    Create a static (non-animated) prime spiral visualization.

    Args:
        size: Size of the spiral grid
        filename: Output filename for the image
    """
    coords = generate_spiral_coordinates(size)
    primes = {coord[2] for coord in coords if is_prime(coord[2])}

    fig, ax = plt.subplots(figsize=(14, 14))
    ax.set_aspect('equal')
    ax.set_xlim(-size/2 - 1, size/2 + 1)
    ax.set_ylim(-size/2 - 1, size/2 + 1)
    ax.set_facecolor('#0a0a0a')
    fig.patch.set_facecolor('#0a0a0a')

    ax.set_xticks([])
    ax.set_yticks([])

    # Draw all cells at once
    for x, y, value in coords:
        if value in primes:
            color = '#00ff41'
            alpha = 0.9
        else:
            color = '#1a1a1a'
            alpha = 0.3

        rect = Rectangle((x - 0.5, y - 0.5), 1, 1,
                       facecolor=color, edgecolor='#333333',
                       linewidth=0.3, alpha=alpha)
        ax.add_patch(rect)

    prime_count = len(primes)
    ax.text(0, size/2 + 0.5, 'Prime Spiral (Ulam Spiral)',
           ha='center', va='bottom', fontsize=24,
           color='white', weight='bold')
    ax.text(0, -size/2 - 0.5,
           f'Total Numbers: {len(coords)} | Primes: {prime_count}',
           ha='center', va='top', fontsize=16, color='white')

    plt.tight_layout()
    plt.savefig(filename, dpi=150, facecolor='#0a0a0a')
    print(f"Static spiral saved to {filename}")
    plt.close()


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description='Generate animated or static prime spiral visualizations')
    parser.add_argument('--size', type=int, default=50,
                       help='Size of the spiral grid (default: 50)')
    parser.add_argument('--static', action='store_true',
                       help='Generate static image instead of animation')
    parser.add_argument('--save', type=str, default=None,
                       help='Save animation to file (e.g., spiral.gif)')
    parser.add_argument('--fps', type=int, default=30,
                       help='Frames per second for animation (default: 30)')

    args = parser.parse_args()

    if args.static:
        create_static_spiral(size=args.size)
    else:
        animator = PrimeSpiralAnimator(size=args.size, fps=args.fps)
        animator.animate(save_as=args.save)
