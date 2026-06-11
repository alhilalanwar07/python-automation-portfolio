import tensorflow as tf
print(tf.__version__)  # Should return 2.x.x
print(tf.config.list_physical_devices('GPU'))  # Check GPU detection