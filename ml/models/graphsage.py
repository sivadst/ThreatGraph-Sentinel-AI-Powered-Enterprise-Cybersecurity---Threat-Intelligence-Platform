import torch
import torch.nn.functional as F
from torch_geometric.nn import SAGEConv
import os

class GraphSAGEModel(torch.nn.Module):
    def __init__(self, in_channels, hidden_channels, out_channels):
        super(GraphSAGEModel, self).__init__()
        self.conv1 = SAGEConv(in_channels, hidden_channels)
        self.conv2 = SAGEConv(hidden_channels, out_channels)

    def forward(self, x, edge_index):
        x = self.conv1(x, edge_index)
        x = F.relu(x)
        x = F.dropout(x, p=0.5, training=self.training)
        x = self.conv2(x, edge_index)
        return F.log_softmax(x, dim=1)

def save_graphsage(model, path="backend/models/weights/graphsage.pt"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    torch.save(model.state_dict(), path)

def load_graphsage(in_channels, hidden_channels, out_channels, path="backend/models/weights/graphsage.pt"):
    model = GraphSAGEModel(in_channels, hidden_channels, out_channels)
    if os.path.exists(path):
        model.load_state_dict(torch.load(path))
        model.eval()
    return model
