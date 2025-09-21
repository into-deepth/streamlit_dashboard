# Mall CCTV Analytics Dashboard

A real-time mall surveillance analytics application built with Streamlit, YOLOv7, and PyTorch.

## Features

- 🎥 **Multi-video Processing**: Upload and analyze multiple CCTV videos simultaneously
- 👥 **Visitor Analytics**: Count unique visitors, track movement patterns
- 🗺️ **Heat Maps**: Visual representation of crowd density and popular areas  
- ⏱️ **Dwell Time Analysis**: Average time spent in different areas
- 📊 **Shopping Behavior**: Identify shoppers vs window shoppers
- 📱 **Interactive Dashboard**: User-friendly web interface
- 📦 **Downloadable Results**: Get processed videos and detailed reports

## Live Demo

🔗 **[Try the live app here](https://your-app-url.streamlit.app)**

## How to Use

1. **Upload Videos**: Drag and drop your CCTV video files (MP4, AVI, MOV)
2. **Adjust Settings**: Configure confidence and IoU thresholds in the sidebar
3. **Run Analysis**: Click "Analyze All Videos" to start processing
4. **Download Results**: Get processed videos, analytics reports, and heat maps

## Technology Stack

- **Frontend**: Streamlit
- **Object Detection**: YOLOv7
- **Deep Learning**: PyTorch
- **Computer Vision**: OpenCV
- **Analytics**: NumPy, Pandas, Matplotlib

## Sample Output

The application provides:
- Processed videos with bounding boxes around detected people
- JSON reports with visitor statistics and area analysis
- Heat map visualizations showing crowd density
- Downloadable ZIP files containing all results

## Local Development

```bash
# Clone the repository
git clone https://github.com/into-deepth/streamlit_dashboard.git
cd streamlit_dashboard

# Install dependencies
pip install -r requirements.txt

# Run the application
streamlit run app_cloud.py
```

## Deployment

This application is deployed on Streamlit Cloud and automatically downloads required model weights on first run.

## Performance

- Processes videos at ~8-10 FPS on cloud infrastructure
- Supports multiple video formats and resolutions
- Optimized for CPU-based inference

## Privacy & Security

- Videos are processed temporarily and not stored permanently
- All processing happens in isolated cloud containers
- No personal data is collected or retained

---

**Built with ❤️ for retail analytics and crowd management**