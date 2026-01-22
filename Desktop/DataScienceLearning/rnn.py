import torch
import torch.nn as nn

# toy vocabulary of 3 words
vocab = {"I": 0, "love": 1, "pizza": 2}

# input sequence: "I love pizza"
sequence = torch.tensor([vocab["I"], vocab["love"], vocab["pizza"]])

# RNN setup: input size = vocab size (3), hidden size = 4
rnn = nn.RNN(input_size=3, hidden_size=4, batch_first=True)

# one-hot encode the input
one_hot = torch.nn.functional.one_hot(sequence, num_classes=3).float()
one_hot = one_hot.unsqueeze(0)  # add batch dimension

# run it through the RNN
output, hidden = rnn(one_hot)

print("Output at each step:")
print(output)
print("\nFinal hidden state:")
print(hidden)
