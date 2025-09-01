import cv2                      # OpenCV: used to read, draw, and edit images
import matplotlib.pyplot as plt  # Matplotlib: used to display the final image

# Step 1: Load the Image
image_path = 'example.jpg'       # Path (location) of the image
image = cv2.imread(image_path)   # Reads the image in BGR format (default in OpenCV)

# Convert BGR to RGB for correct color display with matplotlib
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)  # Converts colors to show properly in matplotlib

# Get image dimensions
height, width, _ = image_rgb.shape  # Finds height and width of the image

# Step 2: Draw Two Rectangles Around Interesting Regions
# Rectangle 1: Top-left corner
rect1_width, rect1_height = 150, 150           # Size of first rectangle
top_left1 = (20, 20)                           # Starting point (x=20, y=20)
bottom_right1 = (top_left1[0] + rect1_width, top_left1[1] + rect1_height)  # Opposite corner
cv2.rectangle(image_rgb, top_left1, bottom_right1, (0, 255, 255), 3)  # Draws yellow rectangle

# Rectangle 2: Bottom-right corner
rect2_width, rect2_height = 200, 150           # Size of second rectangle
top_left2 = (width - rect2_width - 20, height - rect2_height - 20)  # Start point with padding
bottom_right2 = (top_left2[0] + rect2_width, top_left2[1] + rect2_height)  # Opposite corner
cv2.rectangle(image_rgb, top_left2, bottom_right2, (255, 0, 255), 3)  # Draws magenta rectangle

# Step 3: Draw Circles at the Centers of Both Rectangles
center1_x = top_left1[0] + rect1_width // 2    # X-center of rectangle 1
center1_y = top_left1[1] + rect1_height // 2   # Y-center of rectangle 1
center2_x = top_left2[0] + rect2_width // 2    # X-center of rectangle 2
center2_y = top_left2[1] + rect2_height // 2   # Y-center of rectangle 2

cv2.circle(image_rgb, (center1_x, center1_y), 15, (0, 255, 0), -1)  # Green filled circle at center 1
cv2.circle(image_rgb, (center2_x, center2_y), 15, (0, 0, 255), -1)  # Red filled circle at center 2

# Step 4: Draw Connecting Lines Between Centers of Rectangles
cv2.line(image_rgb, (center1_x, center1_y), (center2_x, center2_y), (0, 255, 0), 3)  # Connects two centers with line

# Step 5: Add Text Labels for Regions and Centers
font = cv2.FONT_HERSHEY_SIMPLEX  # Font style for text
cv2.putText(image_rgb, 'Region 1', (top_left1[0], top_left1[1] - 10), font, 0.7, (0, 255, 255), 2, cv2.LINE_AA)  # Label above rectangle 1
cv2.putText(image_rgb, 'Region 2', (top_left2[0], top_left2[1] - 10), font, 0.7, (255, 0, 255), 2, cv2.LINE_AA)  # Label above rectangle 2
cv2.putText(image_rgb, 'Center 1', (center1_x - 40, center1_y + 40), font, 0.6, (0, 255, 0), 2, cv2.LINE_AA)     # Label near circle 1
cv2.putText(image_rgb, 'Center 2', (center2_x - 40, center2_y + 40), font, 0.6, (0, 0, 255), 2, cv2.LINE_AA)     # Label near circle 2

# Step 6: Add Bi-Directional Arrow Representing Height
arrow_start = (width - 50, 20)         # Arrow starts near top-right
arrow_end = (width - 50, height - 20)  # Arrow ends near bottom-right

# Draw arrows in both directions
cv2.arrowedLine(image_rgb, arrow_start, arrow_end, (255, 255, 0), 3, tipLength=0.05)  # Down arrow
cv2.arrowedLine(image_rgb, arrow_end, arrow_start, (255, 255, 0), 3, tipLength=0.05)  # Up arrow

# Annotate the height value
height_label_position = (arrow_start[0] - 150, (arrow_start[1] + arrow_end[1]) // 2)  # Place text in the middle
cv2.putText(image_rgb, f'Height: {height}px', height_label_position, font, 0.8, (255, 255, 0), 2, cv2.LINE_AA)  # Show height text

# Step 7: Display the Annotated Image
plt.figure(figsize=(12, 8))             # Set display size
plt.imshow(image_rgb)                   # Show the edited image
plt.title('Annotated Image with Regions, Centers, and Bi-Directional Height Arrow')  # Add title
plt.axis('off')                         # Hide axes
plt.show()                              # Display everything
