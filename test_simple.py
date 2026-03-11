#!/usr/bin/env python3
import sys
print("Python executable:", sys.executable, flush=True)
print("Python version:", sys.version, flush=True)

try:
    import matplotlib
    print("matplotlib version:", matplotlib.__version__, flush=True)
    
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import numpy as np
    
    print("Creating figure...", flush=True)
    plt.figure(figsize=(10, 6))
    x = np.array([0, 1, 2, 3, 4, 5])
    y = np.array([1, 4, 2, 5, 3, 6])
    plt.plot(x, y, marker='o')
    plt.xlabel('X axis')
    plt.ylabel('Y axis')
    plt.title('Test Chart')
    
    output_file = '/Users/mia/Documents/cursor_projects/draw_fig/test_output.png'
    print(f"Saving to: {output_file}", flush=True)
    plt.savefig(output_file, dpi=150)
    print("File saved successfully!", flush=True)
    plt.close()
    
    import os
    if os.path.exists(output_file):
        print(f"File exists! Size: {os.path.getsize(output_file)} bytes", flush=True)
    else:
        print("File was NOT created!", flush=True)
        
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}", flush=True)
    import traceback
    traceback.print_exc()

