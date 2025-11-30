from PIL import Image

def main():
    try:
        # Open the image
        img = Image.open("picture.jpg")
        
        # Get original dimensions
        width, height = img.size
        
        # Calculate new dimensions (half the original size)
        new_width = width // 2
        new_height = height // 2
        
        # Resize the image - need to pass as tuple (width, height)
        img = img.resize((new_width, new_height))
        
        # Save the resized image
        img.save("resized_picture.jpg")
        print("Image resized successfully!")
        
    except IOError:
        print("Error: Could not open or process the image file")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()