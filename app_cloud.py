import streamlit as st
import os
import shutil
import gdown
from mall_analytics import UnifiedMallAnalytics

# Download YOLOv7 weights if not present
@st.cache_resource
def download_yolo_weights():
    """Download YOLOv7 weights for cloud deployment"""
    if not os.path.exists("yolov7.pt"):
        with st.spinner("🔄 Downloading YOLOv7 model weights (first time only)..."):
            try:
                # Download YOLOv7 weights
                gdown.download(
                    'https://github.com/WongKinYiu/yolov7/releases/download/v0.1/yolov7.pt',
                    'yolov7.pt',
                    quiet=False
                )
                st.success("✅ YOLOv7 weights downloaded successfully!")
            except Exception as e:
                st.error(f"❌ Failed to download weights: {e}")
                # Fallback to smaller model
                try:
                    gdown.download(
                        'https://github.com/WongKinYiu/yolov7/releases/download/v0.1/yolov7-tiny.pt',
                        'yolov7.pt',
                        quiet=False
                    )
                    st.info("📦 Using YOLOv7-tiny as fallback")
                except:
                    st.error("❌ Could not download any model weights")
                    return False
    return True

# Page config
st.set_page_config(
    page_title="Mall CCTV Analytics", 
    page_icon="🏬",
    layout="wide"
)

st.title("🏬 Mall CCTV Analytics Dashboard")
st.markdown("**Real-time visitor analytics and crowd behavior analysis for retail spaces**")

# Sidebar with information
with st.sidebar:
    st.header("ℹ️ About")
    st.markdown("""
    This application analyzes CCTV footage from malls to provide:
    - 👥 Visitor counting and tracking
    - 🗺️ Heat maps of popular areas
    - ⏱️ Dwell time analysis
    - 📊 Shopping behavior insights
    
    **Supported formats:** MP4, AVI, MOV
    """)
    
    st.header("⚙️ Settings")
    conf_threshold = st.slider("Confidence Threshold", 0.1, 0.9, 0.25, 0.05)
    iou_threshold = st.slider("IoU Threshold", 0.1, 0.9, 0.45, 0.05)

# Download weights
if not download_yolo_weights():
    st.stop()

# Upload multiple videos
uploaded_files = st.file_uploader(
    "📤 Upload CCTV video files for analysis",
    type=["mp4", "avi", "mov"],
    accept_multiple_files=True,
    help="Select one or more video files to analyze. Processing time depends on video length and complexity."
)

if uploaded_files:
    os.makedirs("uploads", exist_ok=True)
    os.makedirs("results", exist_ok=True)

    # Show uploaded files
    st.subheader(f"📁 Uploaded Files ({len(uploaded_files)})")
    cols = st.columns(min(len(uploaded_files), 3))
    
    for i, uploaded_file in enumerate(uploaded_files):
        with cols[i % 3]:
            st.write(f"**{uploaded_file.name}**")
            st.write(f"Size: {uploaded_file.size / (1024*1024):.1f} MB")
            
            # Save file
            video_path = os.path.join("uploads", uploaded_file.name)
            with open(video_path, "wb") as f:
                f.write(uploaded_file.read())
            
            # Show video preview
            st.video(video_path)

    # Analysis section
    st.subheader("🚀 Run Analysis")
    
    if st.button("▶️ Analyze All Videos", type="primary"):
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for idx, uploaded_file in enumerate(uploaded_files):
            base_name, _ = os.path.splitext(uploaded_file.name)
            video_path = os.path.join("uploads", uploaded_file.name)
            output_video = os.path.join("results", f"{base_name}_result.mp4")
            
            status_text.text(f"Processing video {idx+1}/{len(uploaded_files)}: {uploaded_file.name}")
            progress_bar.progress((idx) / len(uploaded_files))

            try:
                # Run analytics with user settings
                with st.spinner(f"🔄 Analyzing {uploaded_file.name}..."):
                    core = UnifiedMallAnalytics(
                        video=video_path, 
                        weights="yolov7.pt", 
                        output=output_video
                    )
                    core.run(
                        video_path, 
                        output_video, 
                        conf_thres=conf_threshold, 
                        iou_thres=iou_threshold
                    )

                st.success(f"✅ Analysis completed: {uploaded_file.name}")

                # Results section
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("📹 Processed Video")
                    if os.path.exists(output_video):
                        st.video(output_video)
                    else:
                        st.warning("⚠️ Processed video not found")

                with col2:
                    st.subheader("📊 Analytics Reports")
                    
                    # Check for various report files
                    report_files = [
                        f"results/{base_name}_himanshu_report.json",
                        f"results/{base_name}_deep_report.json", 
                        "mall_analytics_report.json"
                    ]
                    
                    for report_file in report_files:
                        if os.path.exists(report_file):
                            with open(report_file, 'r') as f:
                                import json
                                report_data = json.load(f)
                                st.json(report_data)
                            
                            # Download button for report
                            with open(report_file, 'rb') as f:
                                st.download_button(
                                    label=f"⬇️ Download {os.path.basename(report_file)}",
                                    data=f.read(),
                                    file_name=os.path.basename(report_file),
                                    mime="application/json"
                                )

                # Create downloadable zip
                zip_dir = os.path.join("results", f"{base_name}_outputs")
                os.makedirs(zip_dir, exist_ok=True)

                # Copy all result files
                result_files = [output_video] + [f for f in report_files if os.path.exists(f)]
                for file_path in result_files:
                    if os.path.exists(file_path):
                        shutil.copy(file_path, zip_dir)

                # Add heatmap if exists
                if os.path.exists("mall_crowd_heatmap.png"):
                    shutil.copy("mall_crowd_heatmap.png", zip_dir)

                zip_path = shutil.make_archive(zip_dir, "zip", zip_dir)

                # Download all results
                with open(zip_path, "rb") as f:
                    st.download_button(
                        label=f"📦 Download All Results for {uploaded_file.name}",
                        data=f.read(),
                        file_name=f"{base_name}_complete_analysis.zip",
                        mime="application/zip"
                    )

            except Exception as e:
                st.error(f"❌ Error processing {uploaded_file.name}: {str(e)}")
                st.exception(e)
            
            progress_bar.progress((idx + 1) / len(uploaded_files))
        
        status_text.text("🎉 All videos processed successfully!")
        st.balloons()

else:
    st.info("👆 Please upload video files to begin analysis")
    
    # Demo section
    st.subheader("🎯 How it works")
    st.markdown("""
    1. **Upload** your CCTV video files (MP4, AVI, MOV)
    2. **Adjust** detection thresholds in the sidebar if needed
    3. **Click** 'Analyze All Videos' to start processing
    4. **Download** processed videos and analytics reports
    
    The system uses advanced YOLO object detection to track visitors and analyze their behavior patterns.
    """)

# Footer
st.markdown("---")
st.markdown("**Mall CCTV Analytics** | Powered by YOLOv7 & Streamlit")