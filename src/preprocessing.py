import numpy as np
def normalize_images(images):
    image_norm=images/255.0
    return image_norm 
def flatten_images(images):
    i=images.shape[0]
    image_flat=images.reshape((i,-1))
    return image_flat
def add_channel_dimension(images):
    image_cnn=images.reshape((*images.shape,1))
    return image_cnn