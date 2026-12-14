
import streamlit as st
import json
from pathlib import Path
from datetime import datetime, timezone

from api_client import make_request
from compare import compare_json


# ------------------------------
# PAGE CONFIGURATION
# ------------------------------

st.set_page_config(
    page_title="VYRO | API Time Machine",
    page_icon="⚡",
    layout="wide"
)


# ------------------------------
# HEADER
# ------------------------------

st.title("⚡ VYRO")
st.subheader("API Time Machine")

st.write(
    "Capture, inspect, save, and compare API responses."
)

st.divider()


# ------------------------------
# SNAPSHOT CAPTURE
# ------------------------------

st.header("API Snapshot Capture")

url = st.text_input(
    "Enter API URL",
    placeholder="https://jsonplaceholder.typicode.com/posts/1"
)

if st.button("Capture & Save Snapshot"):

    if not url.strip():
        st.warning("Please enter an API URL.")

    else:

        with st.spinner("Capturing API response..."):
            result = make_request(url)

        if result["error"]:
            st.error(result["error"])

        else:

            snapshot = {
                "url": url,
                "status_code": result["status_code"],
                "captured_at": datetime.now(timezone.utc).isoformat(),
                "response": result["data"],
                "error": None
            }

            snapshots_dir = Path("snapshots")
            snapshots_dir.mkdir(exist_ok=True)

            filename = (
                "snapshot_"
                + datetime.now(timezone.utc).strftime(
                    "%Y%m%d_%H%M%S_%f"
                )
                + ".json"
            )

            file_path = snapshots_dir / filename

            with open(file_path, "w") as file:
                json.dump(snapshot, file, indent=4)

            st.success("Snapshot captured and saved!")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Status Code", result["status_code"])

            with col2:
                st.metric(
                    "Response Type",
                    type(result["data"]).__name__
                )

            st.subheader("Response Data")
            st.json(result["data"])

            st.caption(f"Saved as: {filename}")


# ------------------------------
# SAVED SNAPSHOTS
# ------------------------------

st.divider()
st.header("Saved Snapshots")

snapshots_dir = Path("snapshots")

if snapshots_dir.exists():

    snapshot_files = sorted(
        snapshots_dir.glob("*.json"),
        key=lambda file: file.stat().st_mtime,
        reverse=True
    )

    if snapshot_files:

        for file in snapshot_files:
            st.write(f"📄 {file.name}")

    else:
        st.info("No snapshots saved yet.")

else:
    st.info("No snapshots saved yet.")


# ------------------------------
# SNAPSHOT COMPARISON
# ------------------------------

st.divider()
st.header("Snapshot Comparison")

snapshot_files = sorted(
    Path("snapshots").glob("*.json"),
    key=lambda file: file.stat().st_mtime
)

if len(snapshot_files) < 2:

    st.info("Capture at least two snapshots to compare.")

else:

    snapshot_names = [
        file.name for file in snapshot_files
    ]

    col1, col2 = st.columns(2)

    with col1:
        old_snapshot_name = st.selectbox(
            "Select older snapshot",
            snapshot_names,
            key="old_snapshot"
        )

    with col2:
        new_snapshot_name = st.selectbox(
            "Select newer snapshot",
            snapshot_names,
            index=1,
            key="new_snapshot"
        )

    if st.button("Compare Snapshots"):

        if old_snapshot_name == new_snapshot_name:

            st.warning("Please select two different snapshots.")

        else:

            old_path = Path("snapshots") / old_snapshot_name
            new_path = Path("snapshots") / new_snapshot_name

            with open(old_path, "r") as file:
                old_snapshot = json.load(file)

            with open(new_path, "r") as file:
                new_snapshot = json.load(file)

            old_response = old_snapshot["response"]
            new_response = new_snapshot["response"]

            changes = compare_json(
                old_response,
                new_response
            )

            if changes:

                st.warning(
                    f"{len(changes)} change(s) detected!"
                )

                for index, change in enumerate(
                    changes, start=1
                ):

                    st.subheader(f"Change {index}")

                    st.write(
                        "**Change Type:**",
                        change["type"]
                    )

                    st.write(
                        "**Field:**",
                        change["field"]
                    )

                    if "old" in change:
                        st.write(
                            "**Old Value:**",
                            change["old"]
                        )

                    if "new" in change:
                        st.write(
                            "**New Value:**",
                            change["new"]
                        )

                    st.divider()

            else:

                st.success("No changes detected!")
