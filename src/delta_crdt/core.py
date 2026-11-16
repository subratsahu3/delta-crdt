"""DeltaCRDT: Observed-Remove Set with Delta Compaction."""

from typing import Dict, Set, Tuple
import uuid


class CompactORSet:
    """
    State-based Observed-Remove Set (OR-Set) CRDT.
    Guarantees strong eventual consistency across decentralized nodes without central coordinators.
    """

    def __init__(self, replica_id: str):
        if not replica_id:
            raise ValueError("Replica ID cannot be empty.")
        self.replica_id = str(replica_id)
        # Element -> Set of (tag_uuid, replica_id)
        self.add_set: Dict[str, Set[Tuple[str, str]]] = {}
        self.remove_set: Dict[str, Set[Tuple[str, str]]] = {}

    def add(self, element: str) -> Tuple[str, str]:
        """Adds an element and associates a unique causal birth tag."""
        tag = (str(uuid.uuid4())[:8], self.replica_id)
        self.add_set.setdefault(element, set()).add(tag)
        return tag

    def remove(self, element: str) -> None:
        """Removes all currently observed instances of element."""
        if element in self.add_set:
            observed = self.add_set[element].copy()
            self.remove_set.setdefault(element, set()).update(observed)

    def read(self) -> Set[str]:
        """Returns active elements whose add tags are not eclipsed by remove tags."""
        live_elements = set()
        for elem, add_tags in self.add_set.items():
            rem_tags = self.remove_set.get(elem, set())
            if add_tags - rem_tags:
                live_elements.add(elem)
        return live_elements

    def compact_tombstones(self) -> int:
        """
        Prunes tombstones for elements where all add tags have been canceled.
        Returns count of pruned elements.
        """
        pruned = 0
        for elem in list(self.add_set.keys()):
            if elem in self.remove_set:
                if self.add_set[elem].issubset(self.remove_set[elem]):
                    del self.add_set[elem]
                    del self.remove_set[elem]
                    pruned += 1
        return pruned

    def merge(self, other: "CompactORSet") -> None:
        """Commutative, associative, and idempotent state merge."""
        for elem, tags in other.add_set.items():
            self.add_set.setdefault(elem, set()).update(tags)
        for elem, tags in other.remove_set.items():
            self.remove_set.setdefault(elem, set()).update(tags)
