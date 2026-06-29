# Project Report: AI Image Colorization Using Deep Learning

## Abstract

This project develops an AI system that converts grayscale images into realistic color images. A U-Net convolutional neural network is trained from scratch using public color image datasets. Images are converted into LAB color space, where the L channel is used as grayscale input and the AB channels are predicted as color information. The system includes training, validation, testing, inference, and a Flask web application.

## Problem Statement

Manual image colorization is time-consuming and requires artistic expertise. Traditional colorization techniques rely on handcrafted features and user hints. The problem is to build a deep learning model that automatically learns color patterns from image data and predicts plausible colors for grayscale inputs.

## Objectives

- Build a U-Net model from scratch for image colorization.
- Train on 5000-10000 public color images.
- Convert images to LAB color space and predict AB channels.
- Optimize training for NVIDIA RTX 2050 4GB VRAM.
- Evaluate using MSE, PSNR, and SSIM.
- Deploy the trained model using Flask.

## Literature Survey

Early image colorization methods used scribble-based interaction and optimization. CNN-based methods improved automation by learning mappings from grayscale to color. U-Net architectures are widely used in image-to-image translation because skip connections preserve spatial details. GAN-based methods improve visual realism by using adversarial loss, while diffusion models can generate multiple plausible colorizations.

## System Architecture

```text
Color Dataset
    |
Resize to 128x128
    |
RGB to LAB Conversion
    |
L Channel Input --------> U-Net --------> Predicted AB Channels
    |                                      |
    +-------------- LAB Merge ------------+
                       |
                 RGB Output Image
```

## Workflow Diagram

```text
Download Dataset
      |
Prepare Train/Val/Test Split
      |
Load Images with DataLoader
      |
Train U-Net with MSE + L1 Loss
      |
Validate and Save Best Model
      |
Evaluate on Test Set
      |
Run Inference or Flask App
```

## Methodology

Images are resized to 128x128 to reduce memory usage. RGB images are converted to LAB color space using OpenCV. The L channel is normalized to `[-1, 1]` and used as input. The AB channels are normalized by dividing by 128 and used as targets. The U-Net predicts two AB channels with a final `tanh` activation.

Training uses AdamW optimizer, mixed precision through `torch.amp`, gradient scaling, validation after every epoch, and checkpoint saving. The best model is selected using lowest validation loss.

## Algorithms Used

- Convolutional Neural Networks
- U-Net image-to-image translation
- LAB color space conversion
- MSE Loss
- L1 Loss
- AdamW optimization
- Mixed precision training
- PSNR and SSIM evaluation

## Loss Function

```text
Total Loss = 0.7 * MSE(AB_pred, AB_true) + 0.3 * L1(AB_pred, AB_true)
```

MSE encourages numerical accuracy. L1 reduces excessive smoothing and improves color sharpness.

## Hardware Optimization

- Batch size `4` or `8`
- Image size `128x128`
- Mixed precision training
- `pin_memory=True` for CUDA
- Compact base channel count of `32`
- Optional `base_channels=16` for low-memory fallback

## Results

After training, the evaluation script reports:

- Mean Squared Error
- Peak Signal-to-Noise Ratio
- Structural Similarity Index

Visual comparison plots show original color image, grayscale input, and predicted color image.

## Future Scope

- Add GAN discriminator for sharper colorization.
- Add attention gates to U-Net skip connections.
- Train on larger and domain-specific datasets.
- Add diffusion-based colorization for multiple plausible outputs.
- Convert model to ONNX for faster real-time deployment.

## Conclusion

The project demonstrates a complete deep learning pipeline for image colorization using PyTorch and OpenCV. It satisfies core computer vision requirements, supports GPU-optimized training, and includes a deployable Flask application.

