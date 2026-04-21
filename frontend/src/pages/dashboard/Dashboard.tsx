import { useQuery } from "@tanstack/react-query";
import { useNavigate } from "react-router-dom";
import { dashboard } from "../../services/api";
import Card from "../../components/ui/Card";
import styles from "./Dashboard.module.css";
import {
  Package, BookmarkCheck, FileText, Truck, Wrench,
  Clock, AlertTriangle, Boxes, CheckCircle,
} from "lucide-react";

type SummaryCard = {
  label: string;
  value: number | string;
  sub?: string;
  icon: React.ReactNode;
  color: string;
  link?: string;
};

export default function Dashboard() {
  const navigate = useNavigate();
  const { data, isLoading } = useQuery({ queryKey: ["dashboard"], queryFn: dashboard.summary });

  if (isLoading) return <div className={styles.loading}>Carregando...</div>;
  if (!data) return null;

  const cards: SummaryCard[] = [
    {
      label: "Total de Equipamentos",
      value: data.total,
      icon: <Boxes size={24} />,
      color: "#383E42",
      link: "/equipamentos",
    },
    {
      label: "Disponíveis (Estoque)",
      value: data.disponivel,
      icon: <CheckCircle size={24} />,
      color: "#22c55e",
      link: "/equipamentos?status=estoque",
    },
    {
      label: "Reservados",
      value: data.reservados,
      icon: <BookmarkCheck size={24} />,
      color: "#f59e0b",
      link: "/reservas",
    },
    {
      label: "Em Contrato",
      value: data.em_contrato,
      icon: <FileText size={24} />,
      color: "#F26635",
      link: "/equipamentos?status=contrato",
    },
    {
      label: "Em Locação",
      value: data.em_locacao,
      icon: <Package size={24} />,
      color: "#3b82f6",
      link: "/equipamentos?status=locacao",
    },
    {
      label: "Backup de Contrato",
      value: data.backup,
      icon: <Package size={24} />,
      color: "#8b5cf6",
      link: "/equipamentos?status=backup",
    },
    {
      label: "Em Demonstração",
      value: data.demonstracao.total,
      sub: `${data.demonstracao.atrasado} atrasados`,
      icon: <Clock size={24} />,
      color: data.demonstracao.atrasado > 0 ? "#ef4444" : "#06b6d4",
      link: "/equipamentos?status=demonstracao",
    },
    {
      label: "Em Manutenção",
      value: data.manutencao,
      icon: <Wrench size={24} />,
      color: "#ec4899",
      link: "/equipamentos?status=manutencao",
    },
    {
      label: "Equipamentos de Fornecedor",
      value: data.fornecedor,
      icon: <Truck size={24} />,
      color: "#64748b",
      link: "/equipamentos",
    },
    {
      label: "Contratos Ativos",
      value: data.contratos.ativos,
      sub: `${data.contratos.a_vencer} a vencer (30 dias)`,
      icon: <FileText size={24} />,
      color: data.contratos.a_vencer > 0 ? "#f59e0b" : "#22c55e",
      link: "/contratos/equipamento",
    },
  ];

  return (
    <div className={styles.page}>
      <div className={styles.header}>
        <h1 className={styles.title}>Dashboard</h1>
        <p className={styles.subtitle}>Visão geral do estoque de ativos</p>
      </div>

      {data.demonstracao.atrasado > 0 && (
        <div className={styles.alert}>
          <AlertTriangle size={16} />
          <span>{data.demonstracao.atrasado} demonstração(ões) com retorno atrasado</span>
        </div>
      )}

      {data.contratos.a_vencer > 0 && (
        <div className={`${styles.alert} ${styles.alertWarning}`}>
          <AlertTriangle size={16} />
          <span>{data.contratos.a_vencer} contrato(s) a vencer nos próximos 30 dias</span>
        </div>
      )}

      <div className={styles.grid}>
        {cards.map((card) => (
          <Card
            key={card.label}
            clickable={!!card.link}
            onClick={() => card.link && navigate(card.link)}
          >
            <div className={styles.cardInner}>
              <div className={styles.cardIcon} style={{ background: card.color + "18", color: card.color }}>
                {card.icon}
              </div>
              <div className={styles.cardContent}>
                <div className={styles.cardValue}>{card.value}</div>
                <div className={styles.cardLabel}>{card.label}</div>
                {card.sub && <div className={styles.cardSub}>{card.sub}</div>}
              </div>
            </div>
          </Card>
        ))}
      </div>
    </div>
  );
}
