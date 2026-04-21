import { useState } from "react";
import { NavLink } from "react-router-dom";
import {
  LayoutDashboard, Package, Inbox, ArrowLeftRight, BookmarkCheck,
  ClipboardList, Folder, Truck, Users, FileText, MapPin, UserCog,
  ChevronDown, ChevronRight, Boxes, Cable,
} from "lucide-react";
import styles from "./Sidebar.module.css";

type NavItem = {
  label: string;
  to?: string;
  icon: React.ReactNode;
  children?: NavItem[];
};

const nav: NavItem[] = [
  { label: "Dashboard", to: "/", icon: <LayoutDashboard size={18} /> },
  { label: "Equipamentos", to: "/equipamentos", icon: <Package size={18} /> },
  { label: "Recebimento", to: "/recebimentos", icon: <Inbox size={18} /> },
  { label: "Movimentação", to: "/movimentacoes", icon: <ArrowLeftRight size={18} /> },
  { label: "Reservas", to: "/reservas", icon: <BookmarkCheck size={18} /> },
  { label: "Inventário", to: "/inventarios", icon: <ClipboardList size={18} /> },
  {
    label: "Cadastro",
    icon: <Folder size={18} />,
    children: [
      { label: "Produtos", to: "/produtos", icon: <Boxes size={16} /> },
      { label: "Acessórios", to: "/acessorios", icon: <Cable size={16} /> },
      { label: "Fornecedores", to: "/fornecedores", icon: <Truck size={16} /> },
      { label: "Clientes", to: "/clientes", icon: <Users size={16} /> },
      {
        label: "Contratos",
        icon: <FileText size={16} />,
        children: [
          { label: "Equipamento", to: "/contratos/equipamento", icon: <Package size={14} /> },
          { label: "Serviço", to: "/contratos/servico", icon: <FileText size={14} /> },
        ],
      },
      { label: "Localizações", to: "/localizacoes", icon: <MapPin size={16} /> },
      { label: "Colaboradores", to: "/colaboradores", icon: <UserCog size={16} /> },
    ],
  },
];

function NavItemComponent({ item, depth = 0 }: { item: NavItem; depth?: number }) {
  const [open, setOpen] = useState(false);
  const hasChildren = !!item.children?.length;

  if (hasChildren) {
    return (
      <div className={styles.group}>
        <button
          className={`${styles.navBtn} ${styles[`depth${depth}`]}`}
          onClick={() => setOpen((v) => !v)}
        >
          <span className={styles.icon}>{item.icon}</span>
          <span className={styles.label}>{item.label}</span>
          {open ? <ChevronDown size={14} /> : <ChevronRight size={14} />}
        </button>
        {open && (
          <div className={styles.children}>
            {item.children!.map((child) => (
              <NavItemComponent key={child.label} item={child} depth={depth + 1} />
            ))}
          </div>
        )}
      </div>
    );
  }

  return (
    <NavLink
      to={item.to!}
      end={item.to === "/"}
      className={({ isActive }) =>
        `${styles.navLink} ${styles[`depth${depth}`]} ${isActive ? styles.active : ""}`
      }
    >
      <span className={styles.icon}>{item.icon}</span>
      <span className={styles.label}>{item.label}</span>
    </NavLink>
  );
}

export default function Sidebar() {
  return (
    <aside className={styles.sidebar}>
      <div className={styles.logo}>
        <span className={styles.logoBrand}>quebeck</span>
        <span className={styles.logoSub}>ativos</span>
      </div>
      <nav className={styles.nav}>
        {nav.map((item) => (
          <NavItemComponent key={item.label} item={item} />
        ))}
      </nav>
    </aside>
  );
}
