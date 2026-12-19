"""Synthetic portfolio demonstration; not a production integration."""
def select(records, persona, stage):
    return [r["question"] for r in records if r["stage"]==stage and r["persona"] in (persona,"all")]
if __name__ == "__main__":
    rows=[{"persona":"all","stage":"returning","question":"Where to find local support?"},{"persona":"partner","stage":"during","question":"How to build a network?"}]
    assert select(rows,"partner","returning")==["Where to find local support?"]
    print(select(rows,"partner","returning"))
