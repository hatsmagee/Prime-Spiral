# Prime Spiral Animation

A beautiful visualization of the **Ulam Spiral** (also known as the Prime Spiral), which reveals fascinating patterns in the distribution of prime numbers.

## Phone web app: PRIMES

Open [`web/index.html`](web/index.html) on your phone (or any browser) for an interactive Ulam spiral:

- Watch primes light up as the spiral grows
- Drag to pan, pinch to zoom, tap a cell to inspect the number
- Replay and resize the grid from the on-screen controls
- Light haptic feedback on primes when the phone supports Vibration API

Serve it locally if you prefer a URL:

```bash
python -m http.server 8000 --directory web
```

Then open `http://localhost:8000` on your phone (same Wi‑Fi) or desktop.

## What is the Ulam Spiral?

The Ulam Spiral is a graphical representation of prime numbers discovered by mathematician Stanislaw Ulam in 1963. By arranging positive integers in a spiral pattern starting from 1 at the center and highlighting prime numbers, interesting diagonal patterns emerge that reveal the non-random distribution of primes.

## Features

- **Mobile web experience**: Touch-friendly interactive spiral in `web/`
- **Animated visualization**: Watch the spiral build up in real-time
- **Static image generation**: Create high-resolution images of the spiral
- **Customizable size**: Generate spirals of any size
- **Save animations**: Export animations as GIF files
- **Clean visualization**: Prime numbers highlighted against a dark background

## Installation

1. Clone this repository:
```bash
git clone https://github.com/hatsmagee/Prime-Spiral.git
cd Prime-Spiral
```

2. Install the required dependencies (for the Python CLI):
```bash
pip install -r requirements.txt
```

## Usage

### Phone / browser (recommended)

Open `web/index.html`, or serve the `web` folder (see above).

### Animated Spiral (Python / desktop)

Run the basic animation with default settings (50x50 grid):
```bash
python prime_spiral.py
```

Customize the size:
```bash
python prime_spiral.py --size 100
```

Save the animation as a GIF:
```bash
python prime_spiral.py --size 50 --save spiral.gif
```

### Static Image

Generate a static high-resolution image:
```bash
python prime_spiral.py --static --size 100
```

### Command Line Arguments

- `--size N`: Set the grid size to N×N (default: 50)
- `--static`: Generate a static image instead of animation
- `--save FILENAME`: Save animation to a file (e.g., `spiral.gif`)
- `--fps N`: Set frames per second for animation (default: 30)

## Examples

### Small animated spiral:
```bash
python prime_spiral.py --size 30
```

### Large static visualization:
```bash
python prime_spiral.py --static --size 200
```

### Create and save an animation:
```bash
python prime_spiral.py --size 75 --save my_prime_spiral.gif --fps 60
```

## How It Works

1. **Spiral Generation**: Numbers are arranged in a spiral pattern starting from 1 at the center
2. **Prime Detection**: Each number is tested for primality using an optimized trial division algorithm
3. **Visualization**:
   - Prime numbers appear in bright green (#00ff41)
   - Non-prime numbers appear in dark gray with low opacity
   - The spiral builds up cell by cell in the animation

## Requirements

- Python 3.7+
- NumPy
- Matplotlib
- Pillow (for saving GIF animations)

## Mathematical Background

The Ulam Spiral demonstrates that prime numbers, while appearing random in a linear sequence, show surprising structure when arranged in a 2D spiral. The diagonal patterns that emerge suggest there may be polynomial relationships between certain primes.

## License

MIT License - Feel free to use and modify this code!

## Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

## Acknowledgments

- Stanislaw Ulam for discovering this fascinating pattern
- The mathematical community for continued research into prime number distribution
