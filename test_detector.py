from detector import annotate_image
from traffic_logic import calculate_signal

image_path = "../uploads/image.png"
output_path = "../output/result.jpg"

lane_counts = annotate_image(image_path, output_path)

print("\n========= SMART SIGNAL =========\n")

for lane, count in lane_counts.items():

    level, signal = calculate_signal(count)

    print(f"{lane}")
    print(f"Vehicles      : {count}")
    print(f"Traffic Level : {level}")
    print(f"Signal Time   : {signal} sec")
    print("-------------------------------")

print("\nAnnotated Image Saved Successfully!")
print("Output Path :", output_path)