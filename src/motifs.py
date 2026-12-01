from itertools import permutations


# codes for the 13 triad types
TRIAD_CODES = [
    3, 6, 7, 10, 11, 15, 21,
    23, 25, 27, 30, 31, 63
]


def triad_class(a, b, c, edges):
    """
    Classify the directed triad formed by nodes a, b, and c.

    Returns:
        1 to 13 for a connected triad.
        None if the triad is disconnected.
    """

    nodes = [a, b, c]
    # make it a set if it isn't one already
    edge_set = edges if isinstance(edges, (set, frozenset)) else set(edges)

    possible_edges = [
        (0, 1),
        (0, 2),
        (1, 0),
        (1, 2),
        (2, 0),
        (2, 1)
    ]

    codes = []

    # try all six possible node orderings
    for ordering in permutations(nodes):

        code = 0

        # check each of the six possible directed edges
        for bit, (source, target) in enumerate(possible_edges):

            actual_edge = (
                ordering[source],
                ordering[target]
            )

            if actual_edge in edge_set:
                code += 2 ** bit

        codes.append(code)

    # smallest code = canonical
    canonical_code = min(codes)

    if canonical_code in TRIAD_CODES:
        return TRIAD_CODES.index(canonical_code) + 1

    return None


from itertools import combinations


def census(nodes, edges):
    """
    Count all 13 connected triad classes in a directed graph.

    Returns a list containing the counts for classes 1 to 13.
    """

    edge_set = set(edges)

    neighbours = {node: set() for node in nodes}

    for u, v in edge_set:
        neighbours[u].add(v)
        neighbours[v].add(u)

    unique_triples = set()

    for v in nodes:
        neighbour_list = sorted(neighbours[v])

        for x, y in combinations(neighbour_list, 2):
            triple = tuple(sorted((v, x, y)))
            unique_triples.add(triple)

    counts = [0] * 13

    for a, b, c in unique_triples:
        class_number = triad_class(a, b, c, edge_set)

        if class_number is None:
            raise AssertionError("A disconnected triple was found")

        counts[class_number - 1] += 1

    assert sum(counts) == len(unique_triples)

    return counts