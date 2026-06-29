# Viva Questions and Answers

1. What is image colorization?
   Image colorization is the process of converting a grayscale image into a color image by predicting missing color information.

2. Why use LAB color space?
   LAB separates brightness from color. The L channel stores lightness, while A and B store color information, making it suitable for grayscale-to-color learning.

3. What is the input and output of the model?
   The input is the normalized L channel. The output is the predicted normalized AB channels.

4. Why use U-Net?
   U-Net preserves spatial details using skip connections between encoder and decoder layers, which is useful for image-to-image tasks.

5. What are skip connections?
   Skip connections pass feature maps from encoder layers to matching decoder layers so the decoder can recover fine image details.

6. Why combine MSE and L1 loss?
   MSE improves pixel-level accuracy, while L1 can reduce over-smoothed outputs and preserve sharper color transitions.

7. What is PSNR?
   PSNR measures reconstruction quality. Higher PSNR usually indicates better similarity to the target image.

8. What is SSIM?
   SSIM measures structural similarity between two images based on luminance, contrast, and structure.

9. What is mixed precision training?
   Mixed precision uses FP16 and FP32 operations to reduce GPU memory usage and speed up training.

10. Why use gradient scaling?
    Gradient scaling prevents very small FP16 gradients from underflowing during backpropagation.

11. Why resize images to 128x128?
    It reduces memory and computation so training can run on a 4GB VRAM GPU.

12. Can the model produce the exact original colors?
    Not always. Colorization is ambiguous because one grayscale value may correspond to many possible colors.

13. Why not use a pre-trained model?
    The project requirement is to train the colorization model from scratch to understand the full deep learning pipeline.

14. How can results be improved?
    Use more data, attention U-Net, perceptual loss, GAN loss, or diffusion-based colorization.

15. What is the role of Flask?
    Flask provides a simple web interface to upload grayscale images, run inference, display the output, and download results.

