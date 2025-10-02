import os
from PIL import Image

def resize_images(input_folder, output_folder, size=(800, 600), format="JPEG"):
    """
    Resize and convert all images in a folder.
    """
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for filename in os.listdir(input_folder):
        if filename.lower().endswith((".jpg", ".jpeg", ".png", ".bmp", ".gif", ".tiff")):
            img_path = os.path.join(input_folder, filename)
            try:
                with Image.open(img_path) as img:
                    img_resized = img.resize(size, Image.Resampling.LANCZOS)
                    
                    # Ensure correct extension
                    new_filename = os.path.splitext(filename)[0] + "." + format.lower()
                    save_path = os.path.join(output_folder, new_filename)

                    img_resized.save(save_path, format=format)
                    print(f"Saved: {save_path}")
            except Exception as e:
                print(f"Could not process {filename}: {e}")

def interactive_resizer():
    while True:
        print("\n--- Image Resizer Tool ---")
        print("Type 'exit' at any prompt to quit.")

        input_folder = input("Enter the input folder path: ").strip()
        if input_folder.lower() == "exit":
            print("Exiting program.")
            break
        if not os.path.isdir(input_folder):
            print("Input folder not found. Try again.")
            continue

        output_folder = input("Enter the output folder path: ").strip()
        if output_folder.lower() == "exit":
            print("Exiting program.")
            break

        try:
            width = input("Enter width (default 800): ").strip()
            height = input("Enter height (default 600): ").strip()

            if width:
                width = int(width)
            else:
                width = 800

            if height:
                height = int(height)
            else:
                height = 600

        except ValueError:
            print("Invalid width/height. Try again.")
            continue

        format = input("Enter format (JPEG/PNG) [default JPEG]: ").strip().upper()
        if format.lower() == "exit":
            print("Exiting program.")
            break
        if format == "":
            format = "JPEG"

        print(f"\nResizing images from '{input_folder}' to '{output_folder}' "
              f"with size ({width}, {height}) and format {format}...\n")

        resize_images(input_folder, output_folder, size=(width, height), format=format)

# Run the tool
if __name__ == "__main__":
    interactive_resizer()
