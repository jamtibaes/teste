import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import Layout from "./components/layout/Layout";
import Dashboard from "./pages/dashboard/Dashboard";
import Equipamentos from "./pages/equipamentos/Equipamentos";
import Recebimentos from "./pages/recebimentos/Recebimentos";
import Movimentacoes from "./pages/movimentacoes/Movimentacoes";
import Reservas from "./pages/reservas/Reservas";
import Inventarios from "./pages/inventarios/Inventarios";
import Produtos from "./pages/produtos/Produtos";
import Acessorios from "./pages/acessorios/Acessorios";
import Fornecedores from "./pages/fornecedores/Fornecedores";
import Clientes from "./pages/clientes/Clientes";
import ContratosEquipamento from "./pages/contratos/ContratosEquipamento";
import ContratosServico from "./pages/contratos/ContratosServico";
import Localizacoes from "./pages/localizacoes/Localizacoes";

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<Layout />}>
          <Route path="/" element={<Dashboard />} />
          <Route path="/equipamentos" element={<Equipamentos />} />
          <Route path="/recebimentos" element={<Recebimentos />} />
          <Route path="/movimentacoes" element={<Movimentacoes />} />
          <Route path="/reservas" element={<Reservas />} />
          <Route path="/inventarios" element={<Inventarios />} />
          <Route path="/produtos" element={<Produtos />} />
          <Route path="/acessorios" element={<Acessorios />} />
          <Route path="/fornecedores" element={<Fornecedores />} />
          <Route path="/clientes" element={<Clientes />} />
          <Route path="/contratos/equipamento" element={<ContratosEquipamento />} />
          <Route path="/contratos/servico" element={<ContratosServico />} />
          <Route path="/localizacoes" element={<Localizacoes />} />
          <Route path="/colaboradores" element={<div style={{ padding: 24 }}><h1>Colaboradores</h1><p>Em desenvolvimento...</p></div>} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}
