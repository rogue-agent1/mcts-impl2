#!/usr/bin/env python3
"""MCTS for game playing (connect-4 style)."""
import sys, random, math

class MCTSNode:
    def __init__(self, state, parent=None, move=None):
        self.state, self.parent, self.move = state, parent, move
        self.children = []; self.visits = 0; self.wins = 0; self.untried = list(state.moves())
    def ucb1(self, c=1.414):
        if self.visits == 0: return float('inf')
        return self.wins/self.visits + c*math.sqrt(math.log(self.parent.visits)/self.visits)
    def best_child(self): return max(self.children, key=lambda n: n.ucb1())
    def best_move_child(self): return max(self.children, key=lambda n: n.visits)

class SimpleGame:
    def __init__(self, board=None, turn=1):
        self.board = board or [0]*9; self.turn = turn
    def moves(self): return [i for i in range(9) if self.board[i]==0] if not self.winner() else []
    def make(self, m):
        b = self.board[:]; b[m] = self.turn
        return SimpleGame(b, 3-self.turn)
    def winner(self):
        for a,b,c in [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]:
            if self.board[a]==self.board[b]==self.board[c]!=0: return self.board[a]
        return 0
    def terminal(self): return self.winner()!=0 or not self.moves()

def mcts(state, iterations=1000):
    root = MCTSNode(state)
    for _ in range(iterations):
        node = root
        s = state
        while node.untried == [] and node.children:
            node = node.best_child(); s = s.make(node.move)
        if node.untried:
            m = random.choice(node.untried); node.untried.remove(m)
            s = s.make(m); child = MCTSNode(s, node, m); node.children.append(child); node = child
        while not s.terminal():
            s = s.make(random.choice(s.moves()))
        w = s.winner(); result = 1 if w == state.turn else (0 if w else 0.5)
        while node:
            node.visits += 1; node.wins += result; node = node.parent
    return root.best_move_child().move

def main():
    random.seed(42); g = SimpleGame()
    for _ in range(9):
        if g.terminal(): break
        m = mcts(g, 500); g = g.make(m)
    syms = {0:"·",1:"X",2:"O"}
    for i in range(3): print("  "+" ".join(syms[g.board[i*3+j]] for j in range(3)))
    print(f"Winner: {g.winner()}")

if __name__ == "__main__": main()
