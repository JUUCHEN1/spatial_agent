from agents import SpatialAgentSystem


def main() -> None:
    system = SpatialAgentSystem()
    system.run_cycle("room_snapshot_001.jpg")


if __name__ == "__main__":
    main()
