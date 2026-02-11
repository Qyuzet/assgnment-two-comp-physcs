import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from scipy.io import wavfile

# Exercise 1.1: Basketball Trajectory
def exercise_1_1():
    print("Exercise 1.1: Basketball Trajectory")
    
    # Given parameters
    v0 = 7  # initial velocity in m/s
    angle = 60  # angle in degrees
    angle_rad = np.radians(angle)
    h0 = 2.2  # initial height in meters
    hoop_distance = 4.6  # distance to hoop in meters
    hoop_height = 3.05  # hoop height in meters
    g = 9.81  # gravity in m/s^2
    
    # Velocity components
    v0x = v0 * np.cos(angle_rad)
    v0y = v0 * np.sin(angle_rad)
    
    # Calculate time when ball hits ground (y = 0)
    # y(t) = h0 + v0y*t - 0.5*g*t^2 = 0
    # Solve quadratic equation: -0.5*g*t^2 + v0y*t + h0 = 0
    a = -0.5 * g
    b = v0y
    c = h0
    t_ground = (-b - np.sqrt(b**2 - 4*a*c)) / (2*a)
    
    # Create time array
    t = np.linspace(0, t_ground, 100)
    
    # Calculate trajectory
    x = v0x * t
    y = h0 + v0y * t - 0.5 * g * t**2
    
    # Plotting
    plt.figure(figsize=(10, 6))
    plt.plot(x, y, 'g--', linewidth=2, label='Ball trajectory')
    plt.axhline(y=0, color='brown', linewidth=3, label='Ground')
    
    # Draw the hoop (as a circle)
    hoop = plt.Circle((hoop_distance, hoop_height), 0.15, color='orange', fill=False, linewidth=3, label='Hoop')
    plt.gca().add_patch(hoop)
    
    plt.xlabel('Distance (m)', fontsize=12)
    plt.ylabel('Height (m)', fontsize=12)
    plt.title('Basketball Trajectory', fontsize=14)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xlim(0, max(x) + 0.5)
    plt.ylim(-0.5, max(y) + 0.5)
    plt.savefig('exercise_1_1.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Exercise 1.1 completed. Saved as 'exercise_1_1.png'\n")

# Exercise 1.2: 3D Surface Plot
def exercise_1_2():
    print("Exercise 1.2: 3D Surface Plot")
    
    # Create grid
    x = np.linspace(-10, 10, 100)
    y = np.linspace(-10, 10, 100)
    X, Y = np.meshgrid(x, y)
    
    # Calculate function values
    Z = -X**2 + X*Y + Y**2
    
    # Create 3D plot
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    surf = ax.plot_surface(X, Y, Z, cmap='viridis', alpha=0.8)
    
    # Set boundaries for z-axis to include min and max
    z_min, z_max = Z.min(), Z.max()
    ax.set_zlim(z_min - 10, z_max + 10)
    
    ax.set_xlabel('X', fontsize=12)
    ax.set_ylabel('Y', fontsize=12)
    ax.set_zlabel('Z', fontsize=12)
    ax.set_title('Surface: f(x,y) = -x² + xy + y²', fontsize=14)
    
    fig.colorbar(surf, shrink=0.5, aspect=5)
    plt.savefig('exercise_1_2.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Exercise 1.2 completed. Saved as 'exercise_1_2.png'\n")

# Exercise 1.3: Function Intersection
def exercise_1_3():
    print("Exercise 1.3: Function Intersection")
    
    # Define functions
    def f(x):
        return x**2 + x - 1
    
    def g(x):
        return -3*x - 1
    
    # Find intersection points by solving f(x) = g(x)
    # x^2 + x - 1 = -3x - 1
    # x^2 + 4x = 0
    # x(x + 4) = 0
    # x = 0 or x = -4
    x_intersect = np.array([0, -4])
    y_intersect = f(x_intersect)
    
    # Create x range for plotting
    x = np.linspace(-6, 2, 200)
    
    # Plotting
    plt.figure(figsize=(10, 6))
    plt.plot(x, f(x), 'b-', linewidth=2, label='f(x) = x² + x - 1')
    plt.plot(x, g(x), 'r-', linewidth=2, label='g(x) = -3x - 1')
    
    # Highlight intersection points
    plt.plot(x_intersect, y_intersect, 'go', markersize=10, label='Intersection points')
    
    # Add labels with coordinates
    for i in range(len(x_intersect)):
        plt.annotate(f'({x_intersect[i]:.0f}, {y_intersect[i]:.0f})', 
                    xy=(x_intersect[i], y_intersect[i]),
                    xytext=(10, 10), textcoords='offset points',
                    fontsize=11, bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.7),
                    arrowprops=dict(arrowstyle='->', connectionstyle='arc3,rad=0'))
    
    plt.xlabel('x', fontsize=12)
    plt.ylabel('y', fontsize=12)
    plt.title('Function Intersection', fontsize=14)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xlim(-6, 2)
    plt.ylim(-5, 15)
    plt.savefig('exercise_1_3.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Exercise 1.3 completed. Saved as 'exercise_1_3.png'\n")

# Exercise 1.4: Histogram
def exercise_1_4():
    print("Exercise 1.4: Histogram of Student Scores")
    
    # Student scores
    scores = [76, 10, 21, 61, 40, 65, 40, 95, 77, 92, 59, 81, 76, 98, 57, 51, 92, 35, 17, 61, 35]
    
    # Create 5 evenly spaced bins (0-20, 20-40, 40-60, 60-80, 80-100)
    bins = [0, 20, 40, 60, 80, 100]
    
    # Plotting
    plt.figure(figsize=(10, 6))
    plt.hist(scores, bins=bins, edgecolor='black', color='skyblue', alpha=0.7)
    plt.xlabel('Score Range', fontsize=12)
    plt.ylabel('Number of Students', fontsize=12)
    plt.title('Distribution of Student Scores', fontsize=14)
    plt.xticks([10, 30, 50, 70, 90], ['0-20', '20-40', '40-60', '60-80', '80-100'])
    plt.grid(True, alpha=0.3, axis='y')
    plt.savefig('exercise_1_4.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Exercise 1.4 completed. Saved as 'exercise_1_4.png'\n")

# Exercise 1.5: Audio Waveform
def exercise_1_5():
    print("Exercise 1.5: Audio Waveform")

    # Try to find a .wav file or create a sample one
    try:
        # Try to read an existing .wav file
        sample_rate, data = wavfile.read('sample.wav')
        print(f"Loaded existing audio file: sample.wav")
    except FileNotFoundError:
        # Create a sample .wav file if none exists
        print("No .wav file found. Creating a sample audio file...")
        sample_rate = 44100  # 44.1 kHz
        duration = 2  # seconds
        frequency = 440  # A4 note (Hz)

        t = np.linspace(0, duration, int(sample_rate * duration))
        # Create a simple tone with some modulation
        data = np.sin(2 * np.pi * frequency * t) * np.exp(-t/2)
        data = (data * 32767).astype(np.int16)

        wavfile.write('sample.wav', sample_rate, data)
        print("Created sample.wav")

    # Normalize data to [-1, 1]
    if data.ndim > 1:
        # If stereo, take only one channel
        data = data[:, 0]

    normalized_data = data / np.max(np.abs(data))

    # Create time axis
    time = np.arange(len(normalized_data)) / sample_rate

    # Plot only a portion if the file is too long (first 0.1 seconds for clarity)
    max_time = min(0.1, time[-1])
    mask = time <= max_time

    # Plotting
    plt.figure(figsize=(12, 6))
    plt.plot(time[mask], normalized_data[mask], 'b-', linewidth=0.5)
    plt.xlabel('Time (s)', fontsize=12)
    plt.ylabel('Normalized Amplitude', fontsize=12)
    plt.title('Audio Waveform (Normalized)', fontsize=14)
    plt.ylim(-1.1, 1.1)
    plt.grid(True, alpha=0.3)
    plt.axhline(y=0, color='k', linewidth=0.5)
    plt.savefig('exercise_1_5.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Exercise 1.5 completed. Saved as 'exercise_1_5.png'\n")

# Main function to run all exercises
def main():
    print("=" * 60)
    print("Computational Physics - Week 2: Graphics and Visualization")
    print("=" * 60)
    print()

    exercise_1_1()
    exercise_1_2()
    exercise_1_3()
    exercise_1_4()
    exercise_1_5()

    print("=" * 60)
    print("All exercises completed successfully!")
    print("=" * 60)

if __name__ == "__main__":
    main()

