import generate_examples
from generate_examples import Config, generate_example
from dataclasses import replace

easy_small = Config(
    classes=5,
    lectures_per_class=2,
    min_duration=1,
    max_duration=3,
    rooms=4,
    teachers=5,
    day_length=8,
    difficulty="easy",
    preferences=True,
    seed=1,
)

generate_example("./generated_files/easy_small", easy_small)

easy_large=replace(
    easy_small,
    classes=15,
    lectures_per_class=3,
    rooms=12,
    teachers=12,
    day_length=12,
    seed=10
)

generate_example("./generated_files/easy_large", easy_large)

hard_small=replace(
    easy_small,
    difficulty="hard"
)

generate_example("./generated_files/hard_small", hard_small)

hard_large=replace(
    easy_large,
    difficulty="hard"
)

generate_example("./generated_files/hard_large", hard_large)

#še impossible in en tight large, da ga ne bo rešil

impossible_small=replace(
    easy_small,
    difficulty="impossible"
)

generate_example("./generated_files/impossible_small", impossible_small)


