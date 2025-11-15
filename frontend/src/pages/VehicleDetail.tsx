import { useParams } from 'react-router-dom'
import { useQuery } from '@tanstack/react-query'
import { vehicleApi, maintenanceApi, expenseApi } from '@/lib/api'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { ArrowLeft, Edit, Gauge, Calendar, DollarSign } from 'lucide-react'
import { Link } from 'react-router-dom'
import { formatCurrency, formatDate } from '@/lib/utils'

export default function VehicleDetail() {
  const { id } = useParams<{ id: string }>()
  const vehicleId = parseInt(id || '0')

  const { data: vehicle, isLoading } = useQuery({
    queryKey: ['vehicle', vehicleId],
    queryFn: async () => {
      const response = await vehicleApi.getById(vehicleId)
      return response.data
    },
  })

  const { data: maintenanceRecords } = useQuery({
    queryKey: ['maintenance', 'records', vehicleId],
    queryFn: async () => {
      const response = await maintenanceApi.getRecords(vehicleId)
      return response.data
    },
  })

  const { data: expenses } = useQuery({
    queryKey: ['expenses', vehicleId],
    queryFn: async () => {
      const response = await expenseApi.getAll({ vehicle_id: vehicleId })
      return response.data
    },
  })

  if (isLoading) {
    return (
      <div className="flex items-center justify-center h-96">
        <div className="text-muted-foreground">Loading vehicle...</div>
      </div>
    )
  }

  if (!vehicle) {
    return (
      <div className="flex flex-col items-center justify-center h-96">
        <h2 className="text-2xl font-bold mb-2">Vehicle not found</h2>
        <Link to="/vehicles">
          <Button variant="outline">
            <ArrowLeft className="mr-2 h-4 w-4" />
            Back to Vehicles
          </Button>
        </Link>
      </div>
    )
  }

  const totalExpenses = expenses?.reduce((sum: number, exp: any) => sum + exp.amount, 0) || 0

  return (
    <div className="space-y-8">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-4">
          <Link to="/vehicles">
            <Button variant="outline" size="icon">
              <ArrowLeft className="h-4 w-4" />
            </Button>
          </Link>
          <div>
            <h1 className="text-3xl font-bold">{vehicle.name}</h1>
            <p className="text-muted-foreground">
              {vehicle.year} {vehicle.make} {vehicle.model}
            </p>
          </div>
        </div>
        <Button>
          <Edit className="mr-2 h-4 w-4" />
          Edit Vehicle
        </Button>
      </div>

      {/* Vehicle Info */}
      <div className="grid gap-4 md:grid-cols-3">
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium flex items-center gap-2">
              <Gauge className="h-4 w-4" />
              Current Odometer
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">
              {vehicle.current_odometer?.toLocaleString()}{' '}
              <span className="text-base text-muted-foreground">
                {vehicle.odometer_unit}
              </span>
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium flex items-center gap-2">
              <DollarSign className="h-4 w-4" />
              Total Expenses
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">
              {formatCurrency(totalExpenses)}
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium flex items-center gap-2">
              <Calendar className="h-4 w-4" />
              Maintenance Records
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">
              {maintenanceRecords?.length || 0}
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Details */}
      <Card>
        <CardHeader>
          <CardTitle>Vehicle Details</CardTitle>
        </CardHeader>
        <CardContent>
          <dl className="grid grid-cols-1 gap-4 sm:grid-cols-2">
            {vehicle.vin && (
              <div>
                <dt className="text-sm font-medium text-muted-foreground">VIN</dt>
                <dd className="mt-1 text-sm font-mono">{vehicle.vin}</dd>
              </div>
            )}
            {vehicle.license_plate && (
              <div>
                <dt className="text-sm font-medium text-muted-foreground">License Plate</dt>
                <dd className="mt-1 text-sm font-semibold">{vehicle.license_plate}</dd>
              </div>
            )}
            {vehicle.fuel_type && (
              <div>
                <dt className="text-sm font-medium text-muted-foreground">Fuel Type</dt>
                <dd className="mt-1 text-sm capitalize">{vehicle.fuel_type}</dd>
              </div>
            )}
            {vehicle.engine_size && (
              <div>
                <dt className="text-sm font-medium text-muted-foreground">Engine</dt>
                <dd className="mt-1 text-sm">{vehicle.engine_size}</dd>
              </div>
            )}
            {vehicle.transmission && (
              <div>
                <dt className="text-sm font-medium text-muted-foreground">Transmission</dt>
                <dd className="mt-1 text-sm">{vehicle.transmission}</dd>
              </div>
            )}
            {vehicle.color && (
              <div>
                <dt className="text-sm font-medium text-muted-foreground">Color</dt>
                <dd className="mt-1 text-sm capitalize">{vehicle.color}</dd>
              </div>
            )}
            {vehicle.purchase_date && (
              <div>
                <dt className="text-sm font-medium text-muted-foreground">Purchase Date</dt>
                <dd className="mt-1 text-sm">{formatDate(vehicle.purchase_date)}</dd>
              </div>
            )}
            {vehicle.purchase_price && (
              <div>
                <dt className="text-sm font-medium text-muted-foreground">Purchase Price</dt>
                <dd className="mt-1 text-sm">{formatCurrency(vehicle.purchase_price)}</dd>
              </div>
            )}
          </dl>
        </CardContent>
      </Card>

      {/* Recent Maintenance */}
      {maintenanceRecords && maintenanceRecords.length > 0 && (
        <Card>
          <CardHeader>
            <CardTitle>Recent Maintenance</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-3">
              {maintenanceRecords.slice(0, 5).map((record: any) => (
                <div key={record.id} className="flex justify-between items-start border-b pb-3 last:border-0">
                  <div>
                    <p className="font-medium">{record.title}</p>
                    <p className="text-sm text-muted-foreground">
                      {record.type} • {formatDate(record.completed_date || record.scheduled_date)}
                    </p>
                  </div>
                  {record.total_cost > 0 && (
                    <span className="font-semibold">{formatCurrency(record.total_cost)}</span>
                  )}
                </div>
              ))}
            </div>
          </CardContent>
        </Card>
      )}
    </div>
  )
}
