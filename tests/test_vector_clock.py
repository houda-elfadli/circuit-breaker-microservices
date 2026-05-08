from vector_clock import VectorClock


def test_init():
    vc = VectorClock("A")
    assert vc.clock == {"A": 0}


def test_event():
    vc = VectorClock("A")
    vc.event()
    assert vc.clock["A"] == 1


def test_receive():
    A = VectorClock("A")
    B = VectorClock("B")

    A.event()
    msg = A.send()

    B.receive(msg)

    assert B.clock["A"] == 1
    assert B.clock["B"] == 1