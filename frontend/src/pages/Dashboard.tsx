import { useQuery } from '@tanstack/react-query'
import { dashboardApi } from '@/lib/api'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import {
  Truck,
  Wrench,
  AlertTriangle,
  DollarSign,
  Package,
  Bell,
  TrendingUp,
  Calendar
} from 'lucide-react'
import { formatCurrency } from '@/lib/utils'

export default function Dashboard() {
  const { data: overview, isLoading } = useQuery({
    queryKey: ['dashboard', 'overview'],
    queryFn: async () => {
      const response = await dashboardApi.getOverview()
      return response.data
    },
  })

  const { data: activity } = useQuery({
    queryKey: ['dashboard', 'activity'],
    queryFn: async () => {
      const response = await dashboardApi.getRecentActivity(5)
      return response.data
    },
  })

  if (isLoading) {
    return (
      <div className="flex items-center justify-center h-96">
        <div className="text-muted-foreground">Loading dashboard...</div>
      </div>
    )
  }

  const stats = [
    {
      name: 'Total Vehicles',
      value: overview?.fleet?.total_vehicles || 0,
      icon: Truck,
      description: `${overview?.fleet?.active || 0} active`,
      color: 'text-blue-600',
    },
    {
      name: 'Expenses (30d)',
      value: formatCurrency(overview?.expenses?.last_30_days || 0),
      icon: DollarSign,
      description: `${formatCurrency(overview?.expenses?.average_per_vehicle || 0)} per vehicle`,
      color: 'text-green-600',
    },
    {
      name: 'Upcoming Maintenance',
      value: overview?.maintenance?.upcoming || 0,
      icon: Calendar,
      description: `${overview?.maintenance?.overdue || 0} overdue`,
      color: 'text-purple-600',
    },
    {
      name: 'Low Stock Parts',
      value: overview?.inventory?.low_stock_parts || 0,
      icon: Package,
      description: 'Need reordering',
      color: 'text-orange-600',
    },
  ]

  const alerts = []
  if (overview?.maintenance?.overdue > 0) {
    alerts.push({
      type: 'warning',
      message: `${overview.maintenance.overdue} overdue maintenance task${overview.maintenance.overdue > 1 ? 's' : ''}`,
    })
  }
  if (overview?.reminders?.overdue > 0) {
    alerts.push({
      type: 'warning',
      message: `${overview.reminders.overdue} overdue reminder${overview.reminders.overdue > 1 ? 's' : ''}`,
    })
  }
  if (overview?.inventory?.low_stock_parts > 0) {
    alerts.push({
      type: 'info',
      message: `${overview.inventory.low_stock_parts} part${overview.inventory.low_stock_parts > 1 ? 's' : ''} need reordering`,
    })
  }

  return (
    <div className="space-y-8">
      {/* Page Header */}
      <div>
        <h1 className="text-3xl font-bold tracking-tight">Dashboard</h1>
        <p className="text-muted-foreground">
          Overview of your fleet operations
        </p>
      </div>

      {/* Alerts */}
      {alerts.length > 0 && (
        <div className="space-y-2">
          {alerts.map((alert, i) => (
            <div
              key={i}
              className={`flex items-center gap-3 rounded-lg border p-4 ${
                alert.type === 'warning'
                  ? 'border-orange-200 bg-orange-50 text-orange-900'
                  : 'border-blue-200 bg-blue-50 text-blue-900'
              }`}
            >
              <AlertTriangle className="h-5 w-5" />
              <span className="text-sm font-medium">{alert.message}</span>
            </div>
          ))}
        </div>
      )}

      {/* Stats Grid */}
      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        {stats.map((stat) => {
          const Icon = stat.icon
          return (
            <Card key={stat.name}>
              <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                <CardTitle className="text-sm font-medium">
                  {stat.name}
                </CardTitle>
                <Icon className={`h-4 w-4 ${stat.color}`} />
              </CardHeader>
              <CardContent>
                <div className="text-2xl font-bold">{stat.value}</div>
                <p className="text-xs text-muted-foreground">
                  {stat.description}
                </p>
              </CardContent>
            </Card>
          )
        })}
      </div>

      {/* Recent Activity */}
      <div className="grid gap-4 lg:grid-cols-2">
        {/* Recent Maintenance */}
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <Wrench className="h-5 w-5" />
              Recent Maintenance
            </CardTitle>
          </CardHeader>
          <CardContent>
            {activity?.recent_maintenance?.length > 0 ? (
              <div className="space-y-3">
                {activity.recent_maintenance.map((item: any) => (
                  <div
                    key={item.id}
                    className="flex items-start justify-between border-b pb-3 last:border-0"
                  >
                    <div>
                      <p className="font-medium">{item.title}</p>
                      <p className="text-sm text-muted-foreground">
                        Vehicle #{item.vehicle_id} • {item.type}
                      </p>
                    </div>
                    <span
                      className={`text-xs px-2 py-1 rounded-full ${
                        item.status === 'completed'
                          ? 'bg-green-100 text-green-700'
                          : item.status === 'in_progress'
                          ? 'bg-blue-100 text-blue-700'
                          : 'bg-gray-100 text-gray-700'
                      }`}
                    >
                      {item.status}
                    </span>
                  </div>
                ))}
              </div>
            ) : (
              <p className="text-sm text-muted-foreground">
                No recent maintenance records
              </p>
            )}
          </CardContent>
        </Card>

        {/* Recent Expenses */}
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <TrendingUp className="h-5 w-5" />
              Recent Expenses
            </CardTitle>
          </CardHeader>
          <CardContent>
            {activity?.recent_expenses?.length > 0 ? (
              <div className="space-y-3">
                {activity.recent_expenses.map((item: any) => (
                  <div
                    key={item.id}
                    className="flex items-start justify-between border-b pb-3 last:border-0"
                  >
                    <div>
                      <p className="font-medium">{item.title}</p>
                      <p className="text-sm text-muted-foreground">
                        Vehicle #{item.vehicle_id} • {item.category}
                      </p>
                    </div>
                    <span className="font-semibold">
                      {formatCurrency(item.amount)}
                    </span>
                  </div>
                ))}
              </div>
            ) : (
              <p className="text-sm text-muted-foreground">
                No recent expenses
              </p>
            )}
          </CardContent>
        </Card>
      </div>

      {/* Fleet Status */}
      <Card>
        <CardHeader>
          <CardTitle>Fleet Status</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid gap-4 md:grid-cols-4">
            <div className="text-center">
              <div className="text-3xl font-bold text-green-600">
                {overview?.fleet?.active || 0}
              </div>
              <div className="text-sm text-muted-foreground">Active</div>
            </div>
            <div className="text-center">
              <div className="text-3xl font-bold text-orange-600">
                {overview?.fleet?.in_maintenance || 0}
              </div>
              <div className="text-sm text-muted-foreground">In Maintenance</div>
            </div>
            <div className="text-center">
              <div className="text-3xl font-bold text-blue-600">
                {overview?.fleet?.storage || 0}
              </div>
              <div className="text-sm text-muted-foreground">In Storage</div>
            </div>
            <div className="text-center">
              <div className="text-3xl font-bold text-gray-600">
                {overview?.fleet?.retired || 0}
              </div>
              <div className="text-sm text-muted-foreground">Retired</div>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  )
}
