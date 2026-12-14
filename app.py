
import streamlit as st
import json
from pathlib import Path
from datetime import datetime, timezone

from api_client import make_request
from compare import compare_json
from analyzer import analyze_changes


# ------------------------------
# CONFIGURATION
# ------------------------------

st.set_page_config(
    page_title="VYRO | API Time Machine",
    page_icon="⚡",
    layout="wide"
)

SNAPSHOTS_DIR = Path("snapshots")
SNAPSHOTS_DIR.mkdir(exist_ok=True)


# ------------------------------
# CUSTOM STYLING
# ------------------------------

st.markdown("""
<style>
    .main-title {
        font-size: 42px;
        font-weight: 800;
        letter-spacing: 2px;
    }

    .subtitle {
        color: #888888;
        font-size: 16px;
    }

    div[data-testid="stMetric"] {
        background-color: rgba(128,128,128,0.08);
        padding: 15px;
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)


# ------------------------------
# SIDEBAR
# ------------------------------

st.sidebar.title("⚡ VYRO")
st.sidebar.caption("ENGINEER THE UNEXPECTED")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Capture API",
        "Snapshots",
        "Compare Snapshots"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Developer Intelligence Platform")


# ------------------------------
# HELPER FUNCTIONS
# ------------------------------

def get_snapshots():
    return sorted(
        SNAPSHOTS_DIR.glob("*.json"),
        key=lambda file: file.stat().st_mtime,
        reverse=True
    )


def load_snapshot(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            snapshot = json.load(file)

        if not isinstance(snapshot, dict):
            raise ValueError("Snapshot must be a JSON object.")

        if "response" not in snapshot:
            raise ValueError("Snapshot is missing the response field.")

        return snapshot

    except json.JSONDecodeError:
        st.error(f"Corrupted snapshot file: {file_path.name}")
        return None

    except (OSError, ValueError) as error:
        st.error(f"Could not load {file_path.name}: {error}")
        return None


# ------------------------------
# DASHBOARD
# ------------------------------

if page == "Dashboard":

    st.markdown(
        '<div class="main-title">⚡ VYRO</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">API Time Machine | Developer Intelligence</div>',
        unsafe_allow_html=True
    )

    st.divider()

    snapshots = get_snapshots()

    total_size = sum(
        file.stat().st_size for file in snapshots
    ) / 1024

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Snapshots", len(snapshots))
    col2.metric("Stored Data", f"{total_size:.1f} KB")
    col3.metric("Core Engine", "Operational")

    st.divider()

    st.subheader("Recent Snapshots")

    if snapshots:

        for file in snapshots[:5]:
            st.write(f"📄 {file.name}")

    else:

        st.info("No snapshots yet. Capture your first API response!")

    st.divider()

    st.subheader("About VYRO")

    st.write(
        "VYRO captures API responses, stores snapshots, "
        "compares different versions, and identifies "
        "potentially significant changes."
    )


# ------------------------------
# CAPTURE API
# ------------------------------

elif page == "Capture API":

    st.title("API Snapshot Capture")

    url = st.text_input(
        "Enter API URL",
        placeholder="https://jsonplaceholder.typicode.com/posts/1"
    )

    if st.button("⚡ Capture & Save", use_container_width=True):

        if not url.strip():

            st.warning("Please enter an API URL.")

        else:

            with st.spinner("Capturing API response..."):
                result = make_request(url)

            if result["error"]:

                st.error(result["error"])

                if result["status_code"] is not None:
                    st.metric("Status Code", result["status_code"])

                st.metric(
                    "Time Taken",
                    f"{result['response_time_ms']} ms"
                )

            else:

                snapshot = {
                    "url": url,
                    "status_code": result["status_code"],
                    "captured_at": datetime.now(timezone.utc).isoformat(),
                    "response_time_ms": result["response_time_ms"],
                    "response": result["data"],
                    "error": None
                }

                filename = (
                    "snapshot_"
                    + datetime.now(timezone.utc).strftime(
                        "%Y%m%d_%H%M%S_%f"
                    )
                    + ".json"
                )

                file_path = SNAPSHOTS_DIR / filename

                with open(file_path, "w", encoding="utf-8") as file:
                    json.dump(snapshot, file, indent=4)

                st.success("Snapshot captured successfully!")

                col1, col2 = st.columns(2)

                col1.metric(
                    "Status Code",
                    result["status_code"]
                )

                col2.metric(
                    "Response Time",
                    f"{result['response_time_ms']} ms"
                )

                st.write(
                    "Response Type:",
                    type(result["data"]).__name__
                )

                st.subheader("Response Data")
                st.json(result["data"])

                st.caption(f"Saved as: {filename}")


# ------------------------------
# SAVED SNAPSHOTS
# ------------------------------

elif page == "Snapshots":

    st.title("Saved Snapshots")

    snapshots = get_snapshots()

    search = st.text_input(
        "🔍 Search snapshots",
        placeholder="Search by filename or API URL..."
    )

    filtered_snapshots = []

    for file in snapshots:

        snapshot = load_snapshot(file)

        if snapshot is None:
            continue

        if (
            search.lower() in file.name.lower()
            or search.lower() in snapshot.get("url", "").lower()
        ):
            filtered_snapshots.append(file)

    st.caption(
        f"{len(filtered_snapshots)} snapshot(s) found"
    )

    if filtered_snapshots:

        for file in filtered_snapshots:

            snapshot = load_snapshot(file)

            if snapshot is None:
                continue

            with st.expander(file.name):

                st.write(
                    "**API URL:**",
                    snapshot.get("url", "Unknown")
                )

                st.write(
                    "**Status Code:**",
                    snapshot.get("status_code", "Unknown")
                )

                response_time = snapshot.get("response_time_ms")

                st.write(
                    "**Response Time:**",
                    f"{response_time} ms"
                    if response_time is not None
                    else "N/A (older snapshot)"
                )

                st.write(
                    "**Captured At:**",
                    snapshot.get("captured_at", "Unknown")
                )

                st.subheader("Response")
                st.json(snapshot.get("response"))

                if st.button(
                    "▶ Replay Saved Response",
                    key=f"replay_{file.name}"
                ):

                    st.success(
                        "Replaying saved response — no new API request sent."
                    )

                    st.write(
                        "Original API URL:",
                        snapshot.get("url")
                    )

                    st.write(
                        "Original Status Code:",
                        snapshot.get("status_code")
                    )

                    st.json(snapshot.get("response"))

                if st.button(
                    "🗑️ Delete Snapshot",
                    key=f"delete_{file.name}"
                ):

                    file.unlink()
                    st.success("Snapshot deleted!")
                    st.rerun()

    else:

        st.info("No matching snapshots found.")


# ------------------------------
# COMPARE SNAPSHOTS
# ------------------------------

elif page == "Compare Snapshots":

    st.title("Snapshot Comparison")

    snapshots = get_snapshots()

    valid_snapshots = []

    for file in snapshots:

        snapshot = load_snapshot(file)

        if snapshot is not None:
            valid_snapshots.append(file)

    if len(valid_snapshots) < 2:

        st.info("You need at least two valid snapshots to compare.")

    else:

        snapshot_names = [
            file.name for file in valid_snapshots
        ]

        col1, col2 = st.columns(2)

        with col1:

            old_name = st.selectbox(
                "Older Snapshot",
                snapshot_names,
                index=len(snapshot_names) - 1
            )

        with col2:

            new_name = st.selectbox(
                "Newer Snapshot",
                snapshot_names,
                index=0
            )

        if st.button(
            "Compare Versions",
            use_container_width=True
        ):

            if old_name == new_name:

                st.warning(
                    "Please select two different snapshots."
                )

            else:

                old_snapshot = load_snapshot(
                    SNAPSHOTS_DIR / old_name
                )

                new_snapshot = load_snapshot(
                    SNAPSHOTS_DIR / new_name
                )

                if old_snapshot is not None and new_snapshot is not None:

                    changes = compare_json(
                        old_snapshot["response"],
                        new_snapshot["response"]
                    )

                    report = analyze_changes(changes)

                    st.divider()

                    if report:

                        st.warning(
                            f"{len(report)} change(s) detected!"
                        )

                        high = sum(
                            1 for item in report
                            if item["severity"] == "HIGH"
                        )

                        medium = sum(
                            1 for item in report
                            if item["severity"] == "MEDIUM"
                        )

                        low = sum(
                            1 for item in report
                            if item["severity"] == "LOW"
                        )

                        col1, col2, col3 = st.columns(3)

                        col1.metric("High Severity", high)
                        col2.metric("Medium Severity", medium)
                        col3.metric("Low Severity", low)

                        st.divider()

                        for index, item in enumerate(
                            report,
                            start=1
                        ):

                            with st.expander(
                                f"{index}. {item['field']} — {item['severity']}",
                                expanded=True
                            ):

                                st.write(
                                    "**Change Type:**",
                                    item["type"]
                                )

                                st.write(
                                    "**Severity:**",
                                    item["severity"]
                                )

                                st.write(
                                    "**Details:**",
                                    item["message"]
                                )

                    else:

                        st.success("No changes detected!")
