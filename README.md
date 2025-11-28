# LSB Steganography Tool

This application allows you to hide secret text messages inside images (PNG or BMP) using the Least Significant Bit (LSB) method.

## Features
- **Hide Message**: Embed text into an image without noticeable visual changes.
- **Read Message**: Extract hidden text from a stego-image.
- **Supported Formats**: PNG, BMP (Lossless formats are required).

## Flowchart Logic
'''
graph TD
    %% Bagian 1: Proses Embedding (Penyisipan)
    subgraph Embedding [Proses Embedding / Penyisipan]
        direction TB
        A([Mulai]) --> B[/Input: Citra Cover & Pesan/]
        B --> C[Ubah Pesan ke Biner]
        C --> D[Tambah Delimiter '#####']
        D --> E[Baca Data Piksel RGB]
        E --> F{Apakah semua<br/>bit pesan<br/>sudah masuk?}
        
        F -- Belum --> G[Ganti LSB pada R, G, B<br/>dengan Bit Pesan]
        G --> G2[Pindah ke Piksel Berikutnya]
        G2 --> F
        
        F -- Sudah --> I[/Simpan sebagai<br/>Citra Stego/]
        I --> J([Selesai])
    end

    %% Bagian 2: Proses Extracting (Ekstraksi)
    subgraph Extracting [Proses Extracting / Ekstraksi]
        direction TB
        K([Mulai]) --> L[/Input: Citra Stego/]
        L --> M[Baca Data Piksel]
        M --> N[Ambil LSB dari R, G, B]
        N --> O[Kumpulkan Bit-bit]
        O --> P{Apakah<br/>Delimiter<br/>Ditemukan?}
        
        P -- Tidak --> Q[Pindah ke Piksel Berikutnya]
        Q --> N
        
        P -- Ya --> R[Ubah Bit Biner<br/>menjadi Teks]
        R --> S[/Output: Pesan Rahasia/]
        S --> T([Selesai])
    end
'''

## How to Run
1.  Ensure you have Python installed.
2.  Install the required library:
    ```bash
    pip install Pillow
    ```
3.  Run the GUI application:
    ```bash
    python gui.py
    ```

## Usage
### Hiding a Message
1.  Go to the **Hide Message** tab.
2.  Click **Browse** to select a source image.
3.  Type your secret message in the text area.
4.  Click **Hide Message & Save**.
5.  Choose a location to save the new image (must be .png or .bmp).

### Reading a Message
1.  Go to the **Read Message** tab.
2.  Click **Browse** to select the image containing the hidden message.
3.  Click **Read Message**.
4.  The hidden text will appear in the output area.
