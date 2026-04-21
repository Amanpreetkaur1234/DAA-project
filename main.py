import tkinter as tk
import random
import time
import matplotlib.pyplot as plt
array = []
original_array = []   
BAR_COLOR = "skyblue"
ACTIVE_COLOR = "red"
times = {"Bubble": [], "Merge": [], "Quick": []}
sizes = []
def draw_array(canvas, arr, color_positions={}):
    canvas.delete("all")
    c_width = 700
    c_height = 400
    bar_width = c_width // len(arr)
    for i, val in enumerate(arr):
        x0 = i * bar_width
        y0 = c_height - val
        x1 = (i + 1) * bar_width
        y1 = c_height
        color = color_positions.get(i, BAR_COLOR)
        canvas.create_rectangle(x0, y0, x1, y1, fill=color)
        canvas.create_text(x0 + 10, y0, anchor="s", text=str(val))
    canvas.update_idletasks()
# -------------------------------
# BUBBLE SORT

def bubble_sort(canvas, arr):
    start = time.time()
    n = len(arr)
    for i in range(n):
        for j in range(n - i - 1):
            draw_array(canvas, arr, {j: ACTIVE_COLOR, j+1: ACTIVE_COLOR})
            time.sleep(0.03)
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    draw_array(canvas, arr)
    t = time.time() - start
    times["Bubble"].append(t)
    sizes.append(len(arr))   # keep as is
    result_label.config(text=f"Bubble Sort Time: {round(t,4)} sec")
# -------------------------------
# MERGE SORT
def merge_sort(canvas, arr):
    start = time.time()
    def merge(l, m, r):
        left = arr[l:m+1]
        right = arr[m+1:r+1]
        i = j = 0
        k = l
        while i < len(left) and j < len(right):
            draw_array(canvas, arr, {k: ACTIVE_COLOR})
            time.sleep(0.03)
            if left[i] <= right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1
        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1
    def merge_sort_rec(l, r):
        if l < r:
            m = (l + r) // 2
            merge_sort_rec(l, m)
            merge_sort_rec(m + 1, r)
            merge(l, m, r)
    merge_sort_rec(0, len(arr) - 1)
    draw_array(canvas, arr)
    t = time.time() - start
    times["Merge"].append(t)
    sizes.append(len(arr))
    result_label.config(text=f"Merge Sort Time: {round(t,4)} sec")
# -------------------------------
# QUICK SORT
def quick_sort(canvas, arr):
    start = time.time()
    def partition(low, high):
        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            draw_array(canvas, arr, {j: ACTIVE_COLOR, high: "yellow"})
            time.sleep(0.03)
            if arr[j] < pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1
    def quick_sort_rec(low, high):
        if low < high:
            pi = partition(low, high)
            quick_sort_rec(low, pi - 1)
            quick_sort_rec(pi + 1, high)
    quick_sort_rec(0, len(arr) - 1)
    draw_array(canvas, arr)
    t = time.time() - start
    times["Quick"].append(t)
    sizes.append(len(arr))
    result_label.config(text=f"Quick Sort Time: {round(t,4)} sec")

def generate_array():
    global array, original_array
    original_array = [random.randint(10, 300) for _ in range(size_scale.get())]
    array = original_array.copy()
    draw_array(canvas, array)
    result_label.config(text="New array generated")

def show_performance_chart():
    if not times["Bubble"] and not times["Merge"] and not times["Quick"]:
        result_label.config(text="Run sorting first!")
        return
    plt.figure()
    min_len = min(len(times["Bubble"]), len(times["Merge"]), len(times["Quick"]))
    plt.plot(sizes[:min_len], times["Bubble"][:min_len], marker='o', label="Bubble Sort")
    plt.plot(sizes[:min_len], times["Merge"][:min_len], marker='o', label="Merge Sort")
    plt.plot(sizes[:min_len], times["Quick"][:min_len], marker='o', label="Quick Sort")
    plt.xlabel("Array Size")
    plt.ylabel("Time (seconds)")
    plt.title("Sorting Algorithms Performance Comparison")
    plt.legend()
    plt.grid()
    plt.show()
def start_bubble():
    bubble_sort(canvas, original_array.copy())
def start_merge():
    merge_sort(canvas, original_array.copy())
def start_quick():
    quick_sort(canvas, original_array.copy())
root = tk.Tk()
root.title("📊 Sorting Visualizer")
root.geometry("800x650")
root.configure(bg="#1e1e2e")
tk.Label(root, text="Sorting Visualizer",
         font=("Arial", 20, "bold"),
         bg="#1e1e2e", fg="cyan").pack(pady=10)
canvas = tk.Canvas(root, width=700, height=400, bg="white")
canvas.pack(pady=20)
btn_frame = tk.Frame(root, bg="#1e1e2e")
btn_frame.pack()
tk.Button(btn_frame, text="Generate Array", command=generate_array,
          bg="lightgreen", width=15).grid(row=0, column=0, padx=5, pady=5)
tk.Button(btn_frame, text="Bubble Sort", command=start_bubble,
          bg="lightblue", width=15).grid(row=0, column=1, padx=5, pady=5)
tk.Button(btn_frame, text="Merge Sort", command=start_merge,
          bg="orange", width=15).grid(row=0, column=2, padx=5, pady=5)
tk.Button(btn_frame, text="Quick Sort", command=start_quick,
          bg="pink", width=15).grid(row=0, column=3, padx=5, pady=5)
tk.Button(btn_frame, text="Show Performance",
          command=show_performance_chart,
          bg="yellow", width=20).grid(row=1, column=1, columnspan=2, pady=10)
size_scale = tk.Scale(root, from_=10, to=100,
                      orient=tk.HORIZONTAL,
                      label="Array Size",
                      bg="#1e1e2e", fg="white")
size_scale.set(25)
size_scale.pack(pady=10)
result_label = tk.Label(root, text="",
                        font=("Arial", 12, "bold"),
                        bg="#1e1e2e", fg="lightgreen")
result_label.pack(pady=10)
generate_array()
root.mainloop()