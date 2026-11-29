
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
from skimage.exposure import match_histograms
import io

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="HistoLab | Histogram Matching",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 10% 0%, rgba(37,99,235,.15), transparent 35%),
        radial-gradient(ellipse at 90% 10%, rgba(20,184,166,.10), transparent 35%),
        #080d18;
    color: #edf4ff;
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: #f1f5ff !important;
}

h1 {
    font-size: 48px !important;
    font-weight: 700 !important;
    letter-spacing: -1.5px;
}

h2 {
    font-size: 26px !important;
}

h3 {
    font-size: 20px !important;
}

p, label, span {
    color: #d2deed;
}

div[data-testid="stSidebar"] {
    background: #0d1728;
    border-right: 1px solid #263b55;
}

div[data-testid="stFileUploader"] {
    background: #111d30;
    border: 1px dashed #4c7898;
    border-radius: 16px;
    padding: 18px;
}

div[data-testid="stFileUploader"]:hover {
    border-color: #5eead4;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #14243b, #101a2b);
    border: 1px solid #29415e;
    border-radius: 16px;
    padding: 20px;
}

div[data-testid="stMetricLabel"] {
    color: #9db1cc !important;
}

div[data-testid="stMetricValue"] {
    color: #5eead4 !important;
}

.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(90deg, #0d9488, #2563eb);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px 22px;
    font-weight: 700;
    transition: .2s;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 20px rgba(45,212,191,.25);
    color: white;
}

div[data-testid="stImage"] img {
    border-radius: 16px;
    border: 1px solid #29415e;
}

div[data-testid="stExpander"] {
    background: #111d30;
    border: 1px solid #29415e;
    border-radius: 14px;
}

hr {
    border-color: #263b55;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.caption("✦ IMAGE PROCESSING LABORATORY")

st.title("HistoLab")

st.subheader("Intelligent Histogram Matching Studio")

st.write(
    "Transform image intensity distributions using "
    "reference-based histogram matching."
)

st.divider()


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("## 📊 HistoLab")

    st.caption("IMAGE PROCESSING DASHBOARD")

    st.divider()

    st.markdown("### Processing Settings")

    mode = st.radio(
        "Select matching mode",
        ["Color (RGB)", "Grayscale"]
    )

    show_histograms = st.checkbox(
        "Display histogram analysis",
        value=True
    )

    st.divider()

    st.markdown("### Algorithm Information")

    st.info("""
    **Histogram Matching**

    CDF-based intensity distribution mapping.

    Library: scikit-image
    """)

    st.divider()

    st.caption("Developed as an Image Processing Project")


# ==========================================
# IMAGE UPLOAD SECTION
# ==========================================

st.markdown("## 01. Upload Images")

st.write(
    "Upload a source image and a reference image "
    "to perform histogram matching."
)

col1, col2 = st.columns(2, gap="large")

with col1:

    st.markdown("### 📥 Source Image")

    source_file = st.file_uploader(
        "Choose the image you want to process",
        type=["png", "jpg", "jpeg", "bmp", "webp"],
        key="source"
    )

with col2:

    st.markdown("### 🎯 Reference Image")

    reference_file = st.file_uploader(
        "Choose the reference image",
        type=["png", "jpg", "jpeg", "bmp", "webp"],
        key="reference"
    )


# ==========================================
# PROCESSING FUNCTION
# ==========================================

def perform_histogram_matching(source_image, reference_image, mode):

    source = np.array(source_image)
    reference = np.array(reference_image)

    if mode == "Color (RGB)":

        matched = match_histograms(
            source,
            reference,
            channel_axis=-1
        )

    else:

        source_gray = np.array(
            source_image.convert("L")
        )

        reference_gray = np.array(
            reference_image.convert("L")
        )

        matched = match_histograms(
            source_gray,
            reference_gray
        )

    matched = np.clip(
        matched, 0, 255
    ).astype(np.uint8)

    return source, reference, matched


# ==========================================
# HISTOGRAM FUNCTION
# ==========================================

def plot_histogram(image, title, grayscale=False):

    fig, ax = plt.subplots(figsize=(5, 3))

    if grayscale:

        ax.hist(
            image.ravel(),
            bins=256,
            range=(0, 255),
            color="#5eead4",
            alpha=0.85
        )

    else:

        colors = ["red", "green", "blue"]
        names = ["Red", "Green", "Blue"]

        for i in range(3):

            ax.hist(
                image[:, :, i].ravel(),
                bins=256,
                range=(0, 255),
                color=colors[i],
                alpha=0.4,
                label=names[i]
            )

        ax.legend(
            frameon=False,
            fontsize=8
        )

    ax.set_title(
        title,
        color="white",
        fontsize=12
    )

    ax.set_xlabel(
        "Pixel Intensity",
        color="#a9bdd6"
    )

    ax.set_ylabel(
        "Frequency",
        color="#a9bdd6"
    )

    ax.tick_params(colors="#a9bdd6")

    ax.set_facecolor("#111d30")
    fig.patch.set_facecolor("#111d30")

    for spine in ax.spines.values():
        spine.set_color("#29415e")

    fig.tight_layout()

    return fig


# ==========================================
# MAIN PROCESSING
# ==========================================

if source_file is not None and reference_file is not None:

    try:

        source_image = Image.open(source_file).convert("RGB")
        reference_image = Image.open(reference_file).convert("RGB")

        source, reference, matched = perform_histogram_matching(
            source_image,
            reference_image,
            mode
        )

        grayscale = mode == "Grayscale"

        # ----------------------------------
        # IMAGE COMPARISON
        # ----------------------------------

        st.divider()

        st.markdown("## 02. Visual Comparison")

        st.write(
            "Compare the source image, reference image "
            "and histogram-matched output."
        )

        c1, c2, c3 = st.columns(3, gap="medium")

        with c1:

            st.markdown("### Source Image")

            st.image(
                source if not grayscale else np.array(
                    source_image.convert("L")
                ),
                use_container_width=True
            )

            st.caption(
                f"{source.shape[1]} × {source.shape[0]} pixels"
            )

        with c2:

            st.markdown("### Reference Image")

            st.image(
                reference if not grayscale else np.array(
                    reference_image.convert("L")
                ),
                use_container_width=True
            )

            st.caption(
                f"{reference.shape[1]} × {reference.shape[0]} pixels"
            )

        with c3:

            st.markdown("### Matched Output")

            st.image(
                matched,
                use_container_width=True
            )

            st.caption("Histogram matching completed")


        # ----------------------------------
        # PROCESSING ANALYTICS
        # ----------------------------------

        st.divider()

        st.markdown("## 03. Processing Analytics")

        m1, m2, m3, m4 = st.columns(4)

        m1.metric(
            "Source Width",
            f"{source.shape[1]} px"
        )

        m2.metric(
            "Source Height",
            f"{source.shape[0]} px"
        )

        m3.metric(
            "Processing Mode",
            "RGB" if not grayscale else "Grayscale"
        )

        m4.metric(
            "Status",
            "Completed ✓"
        )


        # ----------------------------------
        # HISTOGRAM ANALYSIS
        # ----------------------------------

        if show_histograms:

            st.divider()

            st.markdown("## 04. Histogram Analysis")

            st.write(
                "Visualize the pixel intensity distributions "
                "of all three images."
            )

            if grayscale:

                source_hist = np.array(
                    source_image.convert("L")
                )

                reference_hist = np.array(
                    reference_image.convert("L")
                )

                output_hist = matched

            else:

                source_hist = source
                reference_hist = reference
                output_hist = matched

            h1, h2, h3 = st.columns(3)

            with h1:

                st.pyplot(
                    plot_histogram(
                        source_hist,
                        "Source Histogram",
                        grayscale
                    ),
                    use_container_width=True
                )

            with h2:

                st.pyplot(
                    plot_histogram(
                        reference_hist,
                        "Reference Histogram",
                        grayscale
                    ),
                    use_container_width=True
                )

            with h3:

                st.pyplot(
                    plot_histogram(
                        output_hist,
                        "Matched Histogram",
                        grayscale
                    ),
                    use_container_width=True
                )


        # ----------------------------------
        # DOWNLOAD OUTPUT
        # ----------------------------------

        st.divider()

        st.markdown("## 05. Export Processed Image")

        output_image = Image.fromarray(matched)

        buffer = io.BytesIO()

        output_image.save(
            buffer,
            format="PNG"
        )

        st.download_button(
            label="⬇ Download Matched Image",
            data=buffer.getvalue(),
            file_name="histogram_matched_output.png",
            mime="image/png",
            type="primary"
        )


        # ----------------------------------
        # ALGORITHM EXPLANATION
        # ----------------------------------

        st.divider()

        with st.expander("🧠 Understand the Histogram Matching Algorithm"):

            st.markdown("""
            ### How Histogram Matching Works

            Histogram matching modifies the pixel intensity
            distribution of a source image so that it resembles
            the distribution of a reference image.

            **Step 1: Source Histogram**

            Calculate the intensity distribution of the source image.

            **Step 2: Reference Histogram**

            Calculate the intensity distribution of the reference image.

            **Step 3: Calculate CDF**

            Convert both histograms into Cumulative Distribution Functions.

            **Step 4: Intensity Mapping**

            Find the mapping between source and reference intensity values.

            **Step 5: Generate Output**

            Replace the source pixel intensities using the calculated mapping.

            ### Mathematical Representation

            Source CDF: `CDF_source(r)`

            Reference CDF: `CDF_reference(z)`

            The algorithm maps source intensity values to reference
            intensity values with corresponding cumulative probabilities.

            **Final Result:** The source image retains its spatial
            structure while its intensity or color distribution
            becomes similar to the reference image.
            """)

    except Exception as e:

        st.error(
            f"An error occurred while processing the images: {e}"
        )

elif source_file is not None or reference_file is not None:

    st.warning(
        "Please upload both the source image and the reference image."
    )

else:

    # ----------------------------------
    # EMPTY STATE
    # ----------------------------------

    st.divider()

    st.info(
        "Upload both a source image and a reference image "
        "to start histogram matching."
    )

    st.markdown("## How to use HistoLab")

    step1, step2, step3 = st.columns(3)

    with step1:

        st.markdown("### 01")

        st.write("Upload your source image.")

    with step2:

        st.markdown("### 02")

        st.write("Upload your reference image.")

    with step3:

        st.markdown("### 03")

        st.write("View and download the matched output.")


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "HISTOLAB | IMAGE PROCESSING PROJECT"
)

st.caption(
    "Histogram Matching Using Cumulative Distribution Functions"
)
