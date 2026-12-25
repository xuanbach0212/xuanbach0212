# Why a detailed Blender scene lags

Every object is made of triangles, and more triangles mean more work for each frame.

My map of Bãi Sau beach in Vũng Tàu, made with Claude, first drew about 28 million triangles and lagged on my MacBook. A light version has about 3 million.

What helped me:

- Keep two files: a light one for walking around and a detailed one for final pictures.
- Hide heavy collections, such as background buildings and people.
- Use Material Preview while working. Rendered view shows real sun and shadows, but it is slower.
- Model one small object from real measurements first. My basket boat alone has 2.9 million triangles.

For a game, export lighter models to an engine such as Unreal, where movement and gameplay happen.
