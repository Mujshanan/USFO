"""Constitutive planar pin-joint port operator for axial Hookean members.

This is a finite-dimensional benchmark, not a universal joint law. Remote
member endpoints are fixed; the common joint translation is the state.
Positive axial force denotes tension. Each port is the force exerted by its
member on the joint, directed from the joint toward the fixed endpoint.
"""
from math import hypot, isfinite


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _norm(a):
    return hypot(*a)


def _mat_vec(A, x):
    return tuple(_dot(row, x) for row in A)


def _solve_2x2(A, b, tol=1e-14):
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    scale = max(1.0, abs(A[0][0]), abs(A[0][1]),
                abs(A[1][0]), abs(A[1][1]))
    if abs(det) <= tol * scale * scale:
        raise ValueError("singular or ill-conditioned joint tangent")
    return ((b[0] * A[1][1] - A[0][1] * b[1]) / det,
            (A[0][0] * b[1] - b[0] * A[1][0]) / det)


class PlanarPinJoint:
    """A rigid translational pin joining axial bars with fixed remote ends.

    Parameters
    ----------
    remote_nodes : mapping label -> (x, y)
        Fixed remote endpoints in one common Cartesian frame.
    rest_lengths : mapping label -> positive float
        Stress-free lengths for the corresponding bars.
    axial_rigidity : mapping label -> positive float
        EA for each bar.
    external_force : (Fx, Fy)
        Applied force on the joint. The pin transmits no end moments.
    """

    def __init__(self, remote_nodes, rest_lengths, axial_rigidity,
                 external_force=(0.0, 0.0)):
        labels = tuple(remote_nodes)
        if len(labels) < 2 or set(labels) != set(rest_lengths) or set(labels) != set(axial_rigidity):
            raise ValueError("at least two matching member labels are required")
        self.labels = labels
        self.remote = {k: tuple(map(float, remote_nodes[k])) for k in labels}
        self.rest = {k: float(rest_lengths[k]) for k in labels}
        self.EA = {k: float(axial_rigidity[k]) for k in labels}
        self.external = tuple(map(float, external_force))
        if len(self.external) != 2 or not all(isfinite(v) for v in self.external):
            raise ValueError("external_force must be a finite planar vector")
        for k in labels:
            if (len(self.remote[k]) != 2 or
                not all(isfinite(v) for v in self.remote[k]) or
                not isfinite(self.rest[k]) or self.rest[k] <= 0 or
                not isfinite(self.EA[k]) or self.EA[k] <= 0):
                raise ValueError("coordinates must be finite; L0 and EA positive")

    def evaluate(self, joint_position):
        """Evaluate port forces, equilibrium residual and tangent at a state."""
        q = tuple(map(float, joint_position))
        if len(q) != 2 or not all(isfinite(v) for v in q):
            raise ValueError("joint_position must be a finite planar vector")
        ports, tangent = {}, [[0.0, 0.0], [0.0, 0.0]]
        for k in self.labels:
            dx = self.remote[k][0] - q[0]
            dy = self.remote[k][1] - q[1]
            length = hypot(dx, dy)
            if length <= 1e-14:
                raise ValueError("joint coincides with a remote endpoint")
            n = (dx / length, dy / length)
            N = self.EA[k] * (length - self.rest[k]) / self.rest[k]
            ports[k] = (N * n[0], N * n[1])
            ka, kg = self.EA[k] / self.rest[k], N / length
            for i in range(2):
                for j in range(2):
                    tangent[i][j] += (ka * n[i] * n[j] +
                                      kg * ((1.0 if i == j else 0.0) -
                                            n[i] * n[j]))
        residual = tuple(sum(ports[k][i] for k in self.labels) +
                         self.external[i] for i in range(2))
        return {
            "joint_position": q,
            "port_forces": ports,
            "external_force": self.external,
            "equilibrium_residual": residual,
            "tangent_stiffness": tuple(tuple(row) for row in tangent),
            "resultant_norm": _norm(residual),
            "moment_about_joint": 0.0,
            "connection_type": "ideal_planar_pin",
        }

    def solve(self, initial_position=(0.0, 0.0), atol=1e-11,
              max_iterations=50):
        """Newton solve of joint equilibrium; returns UNRESOLVED on failure."""
        q = tuple(map(float, initial_position))
        if not isfinite(atol) or atol <= 0 or max_iterations < 1:
            raise ValueError("positive finite tolerance and iteration cap required")
        for iteration in range(max_iterations + 1):
            state = self.evaluate(q)
            if state["resultant_norm"] <= atol:
                state.update(status="EQUILIBRIUM", iterations=iteration)
                return state
            if iteration == max_iterations:
                break
            try:
                step = _solve_2x2(state["tangent_stiffness"],
                                  state["equilibrium_residual"])
            except ValueError:
                break
            # Backtracking avoids accepting a Newton step that increases
            # the equilibrium residual for this local nonlinear model.
            accepted = False
            alpha = 1.0
            for _ in range(20):
                candidate = (q[0] + alpha * step[0],
                             q[1] + alpha * step[1])
                try:
                    trial = self.evaluate(candidate)
                except ValueError:
                    alpha *= 0.5
                    continue
                if trial["resultant_norm"] < state["resultant_norm"]:
                    q, accepted = candidate, True
                    break
                alpha *= 0.5
            if not accepted:
                break
        state = self.evaluate(q)
        state.update(status="UNRESOLVED", iterations=min(max_iterations, iteration),
                     reason="newton_nonconvergence_or_singular_tangent")
        return state


def central_truss_joint_operator():
    """Construct the central c-joint from the physical merge-split truss."""
    from examples.physical_truss_equilibrium import NODES, EDGES, SCALE, EA
    remote = {node: NODES[node] for node in ("a", "b", "d", "e")}
    rest = {}
    rigidity = {}
    for node in remote:
        dx, dy = remote[node][0], remote[node][1]
        rest[node] = SCALE * hypot(dx, dy)
        rigidity[node] = EA
    return PlanarPinJoint(remote, rest, rigidity)


if __name__ == "__main__":
    result = central_truss_joint_operator().solve()
    print(result)
