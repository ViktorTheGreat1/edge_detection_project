import cv2
import numpy as np
import matplotlib.pyplot as plt


def display_image(title, image, original):
    """Utility Function to display an image."""
    fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(10, 5)) 
    if len(image.shape) == 2:
        axes[0].imshow(image, cmap="gray")
    else:
        axes[0].imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    axes[0].set_title(title)
    axes[0].axis('off')
    axes[1].imshow(original, cmap='gray')
    axes[1].set_title("Original Grayscale Image")
    axes[1].axis('off')
    plt.tight_layout()
    plt.show()

def interactive_edge_detection(image_path):
    """Interactive activity for edge detection and filtering"""
    image = cv2.imread(image_path)
    if image is None:
        print("Error: Image not found!")
        return
    

    #Convert to grayscale
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    original_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    display_image("Original Grayscale Image", gray_image, original_image)

    print("Choose an option:")
    print("1. Sobel Edge Detection")
    print("2. Canny Edge Detection")
    print("3. Laplacian Edge Detection")
    print("4. Gaussian Smoothing")
    print("5. Median Filtering")
    print("6. Exit")

    while True:
        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            #Sobel Edge Detection
            sobelx = cv2.Sobel(gray_image, cv2.CV_64F, 1, 0, ksize=3)
            sobely = cv2.Sobel(gray_image, cv2.CV_64F, 0, 1, ksize=3)
            combinedSobel = cv2.bitwise_or(sobelx.astype(np.uint8), sobely.astype(np.uint8))
            display_image("Sobel Edge Detection", combinedSobel, original_image)
            save = input("Do you want to save this photo? (Yes/No) ").lower().strip()
            if save == "yes":
                savestart = r"saved_images"
                name = input("What do you want to name the file? (Only the name, nothing else) ")
                cv2.imwrite(savestart+"/"+name+".jpg", combinedSobel)
            if save == "no":
                continue

        elif choice == "2":
            #Canny Edge Detection
            print("Adjust thresholds for Canny (default: 100 and 200)")
            lowerTresh = int(input("Enter lower threshold: "))
            upperThresh = int(input("Enter upper threshold: "))
            edges = cv2.Canny(gray_image, lowerTresh, upperThresh)
            display_image("Canny Edge Detection", edges, original_image)
            save = input("Do you want to save this photo? (Yes/No) ").lower().strip()
            if save == "yes":
                savestart = r"saved_images"
                name = input("What do you want to name the file? (Only the name, nothing else) ")
                cv2.imwrite(savestart+"/"+name+".jpg", edges)
            if save == "no":
                continue
        
        elif choice == "3":
            #Laplacian Edge Detection
            laplacian = cv2.Laplacian(gray_image, cv2.CV_64F)
            display_image("Laplacian Edge Detection", np.abs(laplacian).astype(np.uint8), original_image)
            save = input("Do you want to save this photo? (Yes/No) ").lower().strip()
            if save == "yes":
                savestart = r"saved_images"
                name = input("What do you want to name the file? (Only the name, nothing else) ")
                cv2.imwrite(savestart+"/"+name+".jpg", np.abs(laplacian).astype(np.uint8))
            if save == "no":
                continue

        elif choice == "4":
            #Gaussian Smoothing
            print("Adjust kernel size for Gaussian blur (must be odd, default: 5)")
            kernel_size = int(input("Enter kernel size (odd number): "))
            blurred = cv2.GaussianBlur(image, (kernel_size, kernel_size), 0)
            display_image(f"Gaussian Smoothed Image (Kernel size: {kernel_size})", blurred, original_image)
            save = input("Do you want to save this photo? (Yes/No) ").lower().strip()
            if save == "yes":
                savestart = r"saved_images"
                name = input("What do you want to name the file? (Only the name, nothing else) ")
                cv2.imwrite(savestart+"/"+name+".jpg", blurred)
            if save == "no":
                continue

        elif choice == "5":
            #Median Filtering
            print("Adjust kernel size for Median filtering (must be odd, default: 5)")
            kernel_size = int(input("Enter kernel size (odd number): "))
            median_filtered = cv2.medianBlur(image, kernel_size)
            display_image(f"Median Filtered Image (Kernel size: {kernel_size})", median_filtered, original_image)
            save = input("Do you want to save this photo? (Yes/No) ").lower().strip()
            if save == "yes":
                savestart = r"saved_images"
                name = input("What do you want to name the file? (Only the name, nothing else) ")
                cv2.imwrite(savestart+"/"+name+".jpg", median_filtered)
            if save == "no":
                continue

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please select a number between 1 and 6.")

# Provide the path to an image for the activity
interactive_edge_detection(r'images\example.jpg')
interactive_edge_detection(r'images\example copy.jpg')