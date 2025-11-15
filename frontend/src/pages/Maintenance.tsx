import { useQuery } from '@tanstack/react-query'
import { maintenanceApi } from '@/lib/api'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Plus, Wrench, Calendar, Clock } from 'lucide-react'
import { formatDate, formatCurrency } from '@/lib/utils'

export default function Maintenance() {
  const { data: records, isLoading } = useQuery({
    queryKey: ['maintenance', 'records'],
    queryFn: async () => {
      const response = await maintenanceApi.getRecords()
      return response.data
    },
  })

  const { data: schedules } = useQuery({
    queryKey: ['maintenance', 'schedules'],
    queryFn: async () => {
      const response = await maintenanceApi.getSchedules()
      return response.data
    },
  })

  if (isLoading) {
    return (
      <div className="flex items-center justify-center h-96">
        <div className="text-muted-foreground">Loading maintenance...</div>
      </div>
    )
  }

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'completed':
        return 'bg-green-100 text-green-700'
      case 'in_progress':
        return 'bg-blue-100 text-blue-700'
      case 'scheduled':
        return 'bg-orange-100 text-orange-700'
      case 'cancelled':
        return 'bg-gray-100 text-gray-700'
      default:
        return 'bg-gray-100 text-gray-700'
    }
  }

  return (
    <div className="space-y-8">
      {/* Page Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Maintenance</h1>
          <p className="text-muted-foreground">
            Track and schedule vehicle maintenance
          </p>
        </div>
        <div className="flex gap-2">
          <Button variant="outline">
            <Calendar className="mr-2 h-4 w-4" />
            Add Schedule
          </Button>
          <Button>
            <Plus className="mr-2 h-4 w-4" />
            Add Record
          </Button>
        </div>
      </div>

      {/* Stats */}
      <div className="grid gap-4 md:grid-cols-4">
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium">Total Records</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{records?.length || 0}</div>
          </CardContent>
        </Card>
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium">Active Schedules</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">
              {schedules?.filter((s: any) => s.is_active).length || 0}
            </div>
          </CardContent>
        </Card>
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium">Completed This Month</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">
              {records?.filter((r: any) => r.status === 'completed').length || 0}
            </div>
          </CardContent>
        </Card>
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium">Upcoming</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">
              {records?.filter((r: any) => r.status === 'scheduled').length || 0}
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Maintenance Records */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Wrench className="h-5 w-5" />
            Maintenance Records
          </CardTitle>
        </CardHeader>
        <CardContent>
          {records && records.length > 0 ? (
            <div className="space-y-3">
              {records.map((record: any) => (
                <div
                  key={record.id}
                  className="flex items-start justify-between border-b pb-3 last:border-0"
                >
                  <div className="flex-1">
                    <div className="flex items-center gap-2">
                      <p className="font-medium">{record.title}</p>
                      <span
                        className={`text-xs px-2 py-1 rounded-full ${getStatusColor(
                          record.status
                        )}`}
                      >
                        {record.status}
                      </span>
                    </div>
                    <div className="mt-1 flex items-center gap-4 text-sm text-muted-foreground">
                      <span>Vehicle #{record.vehicle_id}</span>
                      <span className="capitalize">{record.type.replace('_', ' ')}</span>
                      {record.service_provider && <span>{record.service_provider}</span>}
                    </div>
                    <div className="mt-1 text-sm text-muted-foreground">
                      {record.completed_date
                        ? `Completed: ${formatDate(record.completed_date)}`
                        : record.scheduled_date
                        ? `Scheduled: ${formatDate(record.scheduled_date)}`
                        : 'No date set'}
                    </div>
                  </div>
                  {record.total_cost > 0 && (
                    <div className="text-right">
                      <p className="font-semibold">{formatCurrency(record.total_cost)}</p>
                      {record.labor_cost > 0 && (
                        <p className="text-xs text-muted-foreground">
                          Labor: {formatCurrency(record.labor_cost)}
                        </p>
                      )}
                    </div>
                  )}
                </div>
              ))}
            </div>
          ) : (
            <div className="text-center py-8">
              <Wrench className="mx-auto h-12 w-12 text-muted-foreground mb-4" />
              <h3 className="text-lg font-semibold mb-2">No maintenance records</h3>
              <p className="text-muted-foreground mb-4">
                Start tracking your vehicle maintenance
              </p>
              <Button>
                <Plus className="mr-2 h-4 w-4" />
                Add First Record
              </Button>
            </div>
          )}
        </CardContent>
      </Card>

      {/* Maintenance Schedules */}
      {schedules && schedules.length > 0 && (
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <Clock className="h-5 w-5" />
              Maintenance Schedules
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-3">
              {schedules.map((schedule: any) => (
                <div
                  key={schedule.id}
                  className="flex items-start justify-between border-b pb-3 last:border-0"
                >
                  <div className="flex-1">
                    <p className="font-medium">{schedule.title}</p>
                    <div className="mt-1 flex items-center gap-4 text-sm text-muted-foreground">
                      <span>Vehicle #{schedule.vehicle_id}</span>
                      <span>
                        Every {schedule.interval_value} {schedule.interval_type}
                      </span>
                    </div>
                    {schedule.next_service_date && (
                      <div className="mt-1 text-sm text-muted-foreground">
                        Next: {formatDate(schedule.next_service_date)}
                      </div>
                    )}
                  </div>
                  <div className="flex items-center gap-2">
                    {schedule.estimated_cost > 0 && (
                      <span className="text-sm text-muted-foreground">
                        ~{formatCurrency(schedule.estimated_cost)}
                      </span>
                    )}
                    <span
                      className={`text-xs px-2 py-1 rounded-full ${
                        schedule.is_active
                          ? 'bg-green-100 text-green-700'
                          : 'bg-gray-100 text-gray-700'
                      }`}
                    >
                      {schedule.is_active ? 'Active' : 'Inactive'}
                    </span>
                  </div>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>
      )}
    </div>
  )
}
