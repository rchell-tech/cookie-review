import os
import time


def animate_text(text, delay=0.04):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()


def show_animation():
    os.system("cls" if os.name == "nt" else "clear")
    print("🍪 Cookie Review")
    print("=" * 20)
    time.sleep(0.5)

    print("\nPreparing your review")
    for i in range(4):
        print("🍪" + ("." * i), end="\r", flush=True)
        time.sleep(0.4)
    print("\n")

    animate_text("Customer: Rachel")
    animate_text("Baker: Shining")
    animate_text("Cookie Flavor: Marshmallow Cookies")
    animate_text("Price: Rp10000")

    rating = 8.5
    if rating >= 10:
        review_text = "Review: Excellent Cookie ⭐⭐⭐⭐⭐"
    elif rating >= 7:
        review_text = "Review: Good Cookie ⭐⭐⭐⭐"
    elif rating >= 4:
        review_text = "Review: Average Cookie ⭐⭐⭐"
    else:
        review_text = "Review: Needs Improvement ⭐"

    animate_text(review_text)
    animate_text("Buy Again: YESS!!")


show_animation()
